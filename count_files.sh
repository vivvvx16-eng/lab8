#!/bin/bash

DIR="${1:-.}"

if [ ! -d "$DIR" ]; then
    echo "Error: Directory does not exist"
    exit 1
fi

COUNT=$(find "$DIR" -maxdepth 1 -type f | wc -l)

echo "Number of files in $DIR: $COUNT"
