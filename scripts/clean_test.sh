#!/usr/bin/env bash

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

cd "$PROJECT_DIR" || exit 1

TEST_DIR="$PROJECT_DIR/tests"

if [[ -d "$TEST_DIR" ]]; then
    if find "$TEST_DIR" -mindepth 1 -delete; then
        echo "Tests directory cleaned."
    else
        echo "Failed to clean tests directory."
        exit 1
    fi
else
    echo "Tests directory does not exist."
    exit 1
fi