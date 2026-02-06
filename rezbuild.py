# rezbuild.py
# -*- coding: utf-8 -*-
import os
import sys
import shutil
import subprocess

def run_cmd(cmd, cwd=None, env=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, shell=True, cwd=cwd, check=True, env=env or os.environ)

def clean_build_dir(build_path):
    if os.path.isdir(build_path):
        print(f"🧹 Cleaning build directory (preserve build.rxt): {build_path}")
        for entry in os.listdir(build_path):
            if entry.endswith(".rxt"):
                print(f"🔒 Preserving marker: {entry}")
                continue
            path = os.path.join(build_path, entry)
            if os.path.isdir(path):
                shutil.rmtree(path, ignore_errors=True)
            else:
                os.remove(path)
    else:
        os.makedirs(build_path, exist_ok=True)

def clean_install_dir(install_path):
    if os.path.isdir(install_path):
        print(f"🧹 Removing install directory: {install_path}")
        shutil.rmtree(install_path, ignore_errors=True)

def ensure_source(version, source_root):
    src_dir = os.path.join(source_root, "source", f"abseil-cpp-{version}")
    if not os.path.isdir(src_dir):
        print(f"🔁 Source missing: {src_dir}, running get_source.sh")
        script = os.path.join(source_root, "get_source.sh")
        run_cmd(f"bash {script}", cwd=source_root)
    if not os.path.isdir(src_dir):
        sys.exit(f"❌ Abseil source directory not found after get_source: {src_dir}")
    print(f"✅ Using source directory: {src_dir}")
    return src_dir

def copy_license(src_dir, install_root):
    lic_src = os.path.join(src_dir, "LICENSE")
    if os.path.isfile(lic_src):
        lic_dst = os.path.join(install_root, "LICENSE")
        print(f"📄 Copying LICENSE → {lic_dst}")
        shutil.copy(lic_src, lic_dst)

def copy_package_py(source_root, install_root):
    pkg_src = os.path.join(source_root, "package.py")
    pkg_dst = os.path.join(install_root, "package.py")
    if os.path.isfile(pkg_src):
        print(f"📄 Copying package.py → {pkg_dst}")
        shutil.copy(pkg_src, pkg_dst)

def write_build_marker(build_root):
    marker = os.path.join(build_root, "build.rxt")
    print(f"📝 Touching build marker: {marker}")
    open(marker, "a").close()

def build(source_path, build_path, install_path, targets):
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION", "20240116.1")
    source_root = source_path
    src_dir = ensure_source(version, source_root)

    # install 타겟이면 패키지 위치로 override
    if "install" in targets:
        install_root = f"/core/Linux/APPZ/packages/abseil/{version}"
        clean_install_dir(install_root)
    else:
        install_root = install_path

    # 1) 빌드 디렉터리 초기화
    clean_build_dir(build_path)
    os.makedirs(build_path, exist_ok=True)

    # 2) Configure & Build
    run_cmd(
        f"cmake "
        f"-DCMAKE_INSTALL_PREFIX={install_root} "
        f"-DCMAKE_BUILD_TYPE=Release "
        f"-DBUILD_SHARED_LIBS=ON "
        f"{src_dir}",
        cwd=build_path
    )
    run_cmd("make -j$(nproc)", cwd=build_path)

    # 3) Install & 후처리
    if "install" in targets:
        run_cmd("make install", cwd=build_path)
        copy_license(src_dir, install_root)
        copy_package_py(source_root, install_root)

    # 4) 빌드 마커
    write_build_marker(build_path)
    print(f"✅ abseil-cpp {version} build & install completed: {install_root}")

if __name__ == "__main__":
    build(
        source_path   = os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path    = os.environ["REZ_BUILD_PATH"],
        install_path  = os.environ["REZ_BUILD_INSTALL_PATH"],
        targets       = sys.argv[1:]
    )

