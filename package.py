# -*- coding: utf-8 -*-
name = "abseil"

version = "20240116.1"

authors = ["Google", "M83"]

description = "Abseil C++ Common Libraries"

build_requires = ["cmake-3.26.5", "gcc-11.5.0"]

build_command = "python {root}/rezbuild.py {install}"

def commands():
    env.LD_LIBRARY_PATH.prepend("{root}/lib64")
    env.PKG_CONFIG_PATH.prepend("{root}/lib64/pkgconfig")
    env.CMAKE_PREFIX_PATH.prepend("{root}")
    env.CPATH.prepend("{root}/include")

