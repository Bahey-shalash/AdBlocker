#!/bin/sh
# Build Ad Blocker.app into a folder outside iCloud (codesign fails on synced files).
# Usage: ./build.sh <output folder>
set -eu
out="${1:?usage: ./build.sh <output folder>}"; cd "$(dirname "$0")"
python3 Rules/build.py
xcodegen --quiet
team=$(security find-certificate -c "Apple Development" -p | openssl x509 -noout -subject -nameopt multiline | sed -n 's/ *organizationalUnitName *= //p')
xcodebuild -project AdBlocker.xcodeproj -scheme AdBlocker -configuration Release -derivedDataPath "$out" DEVELOPMENT_TEAM="$team" -quiet build
echo "$out/Build/Products/Release/Ad Blocker.app"
