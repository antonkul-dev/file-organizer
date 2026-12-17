#!/usr/bin/env bash

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

cd "$PROJECT_DIR" || exit 1

# Alle Dateiendungen aus unserem File Organizer
EXTENSIONS=(
    pdf docx doc txt odt xlsx pptx
    jpg jpeg png gif svg webp
    mp4 mkv avi mov webm
    mp3 wav flac ogg aac
    zip rar 7z tar gz
    py java c cpp js html css
    exe msi deb rpm appimage
)

# Tests-Ordner leeren (auch versteckte Dateien und Unterordner)
mkdir -p "$TEST_DIR"
find "$TEST_DIR" -mindepth 1 -maxdepth 1 -exec rm -rf -- {} +

# 50 zufällige Dateien erstellen
for i in $(seq 1 50); do
    RANDOM_INDEX=$((RANDOM % ${#EXTENSIONS[@]}))
    EXTENSION="${EXTENSIONS[$RANDOM_INDEX]}"

    touch "$TEST_DIR/file_$i.$EXTENSION"
done

echo "Created 50 test files in $TEST_DIR."