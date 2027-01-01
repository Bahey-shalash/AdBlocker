<p align="center">
  <img src="docs/icon.png" width="160" alt="Ad Blocker icon: a cartoon koala">
</p>

<h1 align="center">Ad Blocker</h1>

<p align="center">
  A very small ad blocker for Safari on the Mac, built mainly for YouTube.
</p>

<p align="center">
  <img src="YouTube/Resources/on-64.png" width="32" align="center" alt="Koala with open eyes"> <b>on</b>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <img src="YouTube/Resources/off-64.png" width="32" align="center" alt="Koala with crossed eyes"> <b>off</b>
</p>

Click the koala in Safari's toolbar to turn all blocking on or off. The app itself does not need to stay open.

## How it works

<p align="center">
  <img src="docs/how-it-works.png" width="100%" alt="Every site: Safari checks each request against 313 rules and drops the ad servers. YouTube: the video is requested without ads, and a last check removes any ad data that still arrives. The koala switches both on or off.">
</p>

**Every site (1–4).** Safari checks each request against a list of rules before loading it, so blocked ad servers are never contacted. Safari does this itself, so this part of the blocker never sees your pages.

**YouTube (5–8).** YouTube's ads come from the same servers as its videos, so they can't be blocked by address. Instead, the video is requested with a parameter for which YouTube schedules no ads. If ad data still arrives (the dashed rows), a small script removes it before the player reads it. Videos start right away, because YouTube isn't waiting for an ad that never plays.

| Safari extension | What it does | Access |
|---|---|---|
| Ad Blocker | Blocks ad and tracking servers on all sites and hides empty ad boxes | Cannot read pages |
| Ad Blocker for YouTube | Stops YouTube ads, and holds the toolbar button | YouTube only |

The two are independent. If your network already blocks ads, you can leave only **Ad Blocker for YouTube** on.

## Memory

| When | Extra memory |
|---|---|
| App closed, no YouTube page open | 0 MB |
| Blocking on ordinary sites | too small to measure (under 0.1 MB) |
| Each YouTube page | about 0.3 MB |
| Toolbar button, for about 30 seconds after Safari starts or after a click | about 12 MB, then 0 |
| Switching on or off | about 3 MB more for a few seconds |

The app takes up less than 1 MB on disk. Leaving the all-sites part off saves no measurable memory, because Safari keeps its rules in a file and not in memory.

<sub>Measured on macOS 27 with Apple's <code>footprint</code> tool: a small test page in WebKit, Safari's engine, with and without the blocker, 3 to 6 runs each. The YouTube figure is for loading that part of the blocker into the test page, not for a full YouTube video.</sub>

For comparison, [wBlock's published table](https://github.com/0xCUB3/wBlock/blob/main/Adblock_Comparison.md) lists about 40 MB for wBlock, 50 MB for Wipr 2, 100 MB for AdGuard Mini and 120 MB for uBlock Origin Lite. Those numbers were not measured here and may have been measured differently.

## Install

Needs a Mac with Apple silicon (M1 or later) and macOS 15 or later.

1. Download the `.dmg` from [Releases](https://github.com/Bahey-shalash/AdBlocker/releases/latest), open it, and drag **Ad Blocker** to **Applications**. If you are updating, quit Safari first.
2. Open Ad Blocker. The first time, macOS says it can't check the app, because it isn't notarized by Apple. Close that message, go to **System Settings > Privacy & Security**, and click **Open Anyway**.
3. In Ad Blocker, click **Open Safari Settings**. Under Extensions, turn on **Ad Blocker** and **Ad Blocker for YouTube**.
4. For Ad Blocker for YouTube, choose **Always Allow** on youtube.com.

## Build it

This needs Xcode, xcodegen and an Apple Development certificate. Build into a folder outside iCloud, because code signing fails on synced files:

```bash
./build.sh /tmp/adblocker-build
```

It prints where the app and its `.dmg` are. Quit Safari, copy `Ad Blocker.app` to `/Applications`, and open it once. Replacing the app while Safari is open damages Safari's saved state for the extension until the next restart.

To check that Safari accepts the rules, run this. It prints `Rules for all sites: loaded`.

```bash
"/Applications/Ad Blocker.app/Contents/MacOS/Ad Blocker"
```

## Change it

| To change | Edit |
|---|---|
| Blocked servers and hidden page elements | `Rules/domains.txt` and `Rules/build.py`, which turns them into Safari's format |
| YouTube | `YouTube/Resources/youtube.js` and `watch.json` |
| Toolbar button | `YouTube/Resources/switch.js` |
| Icons | `Icon/icon.swift`, which draws every size |
| The diagram | `docs/build_how_it_works.py`, or `docs/how-it-works.svg` in Inkscape |

## If YouTube ads come back

YouTube changes how it delivers ads. First check the `NO_ADS` playback parameter in `youtube.js`, which is also in `watch.json`. uBlock Origin's public `quick-fixes.txt` list usually has the current value.
