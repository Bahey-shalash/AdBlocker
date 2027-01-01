# Ad Blocker

A very small ad blocker for Safari on macOS, built mainly for YouTube.

| Part | What it does | Access |
|---|---|---|
| Ad Blocker (content blocker) | Blocks ad and tracking servers on all sites and hides empty ad boxes. Safari applies the rules itself. | Cannot read pages |
| Ad Blocker for YouTube (web extension) | Stops YouTube from scheduling ads and removes any that arrive. | YouTube only |

The app does not need to stay open. The koala in Safari's toolbar turns all blocking on (open eyes) or off (crossed eyes). Its script, `switch.js`, loads when Safari starts or the button is clicked, and is then unloaded.

## Turn it on

1. Open Ad Blocker and click **Open Safari Settings**.
2. Under Extensions, turn on **Ad Blocker** and **Ad Blocker for YouTube**.
3. For Ad Blocker for YouTube, choose **Always Allow** on youtube.com.

## Change it

- Ad servers: `Rules/domains.txt`, one or more per line. `Rules/build.py` turns them into Safari's format. It also holds the hidden page elements.
- YouTube: `YouTube/Resources/youtube.js` and `watch.json`.
- Icons: `Icon/icon.swift` draws every size.

Build into a folder outside iCloud, because code signing fails on synced files:

    ./build.sh /tmp/adblocker-build

Then copy the printed `Ad Blocker.app` to `/Applications` and open it once. This needs Xcode, xcodegen and an Apple Development certificate.

## If YouTube ads come back

YouTube changes how it delivers ads. The first thing to check is the `NO_ADS` playback parameter in `youtube.js`, which is also in `watch.json`. uBlock Origin's public `quick-fixes.txt` list usually has the current value.

## Installing a new build

Quit Safari first. Replacing the app while Safari is open damages Safari's saved state for the extension until the next restart. To check that Safari accepts the rules, run `"/Applications/Ad Blocker.app/Contents/MacOS/Ad Blocker"` in a terminal: it prints `Rules for all sites: loaded`.
