#!/bin/sh
# Build Ad Blocker.app, for Apple silicon and Intel, and a disk image of it, into a
# folder outside iCloud (codesign fails on synced files).
# Usage: ./build.sh <output folder>
set -eu
out="${1:?usage: ./build.sh <output folder>}"; cd "$(dirname "$0")"
python3 Rules/build.py
xcodegen --quiet
team=$(security find-certificate -c "Apple Development" -p | openssl x509 -noout -subject -nameopt multiline | sed -n 's/ *organizationalUnitName *= //p')
xcodebuild -project AdBlocker.xcodeproj -scheme AdBlocker -configuration Release -destination generic/platform=macOS -derivedDataPath "$out" DEVELOPMENT_TEAM="$team" -quiet build
app="$out/Build/Products/Release/Ad Blocker.app"
version=$(defaults read "$app/Contents/Info" CFBundleShortVersionString)
dmg="$out/Ad-Blocker-$version.dmg"; disk="$out/disk"
rm -rf "$disk" "$dmg"; mkdir "$disk"
ditto "$app" "$disk/Ad Blocker.app"; ln -s /Applications "$disk/Applications"
hdiutil create -quiet -volname "Ad Blocker" -srcfolder "$disk" -fs HFS+ -format ULFO "$dmg"
rm -rf "$disk"
# Xcode registers what it builds, and Safari would then use it over the installed app
/System/Library/Frameworks/CoreServices.framework/Frameworks/LaunchServices.framework/Support/lsregister -u "$app" || true
for part in "$app"/Contents/PlugIns/*.appex; do pluginkit -r "$part" 2>/dev/null || true; done
printf '%s\n' "$app" "$dmg"
