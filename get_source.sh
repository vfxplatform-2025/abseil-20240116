#!/bin/bash
set -e

VER="20240116.1"  # 2024년 1월 16일 최신 LTS 버전
ARCHIVE="abseil-cpp-${VER}.tar.gz"
URL="https://github.com/abseil/abseil-cpp/archive/refs/tags/${VER}.tar.gz"
SRC_DIR="abseil-cpp-${VER}"

cd source

if [ ! -f "$ARCHIVE" ]; then
    echo "📦 Downloading $ARCHIVE"
    wget -O "$ARCHIVE" "$URL" || {
        echo "❌ Failed to download $ARCHIVE"
        exit 1
    }
else
    echo "✅ Archive already exists: $ARCHIVE"
fi

if [ -d "$SRC_DIR" ]; then
    echo "⚠️ Removing existing source directory: $SRC_DIR"
    rm -rf "$SRC_DIR"
fi

echo "📂 Extracting $ARCHIVE"
tar -xzf "$ARCHIVE" || {
    echo "❌ Failed to extract $ARCHIVE"
    exit 1
}

echo "✨ Successfully prepared abseil-cpp source"
