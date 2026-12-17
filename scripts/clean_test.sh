#!/usr/bin/env bash

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

cd "$PROJECT_DIR" || exit 1

TEST_DIR="tests"

if [[ -d "$TEST_DIR" ]]; then
    find "$TEST_DIR" -mindepth 1 -delete
    echo "Tests directory cleaned."
else
    echo "Tests directory does not exist."
    exit 1
fi