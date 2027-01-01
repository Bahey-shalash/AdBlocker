#!/usr/bin/env python3
"""Turn domains.txt and the selectors below into Safari's content blocker format."""
import json, pathlib, re
here = pathlib.Path(__file__).parent
skip = {"segment.com", "mixpanel.com", "amplitude.com", "branch.io", "app.link", "prebid.org"}  # also host logins, links or docs
text = re.sub(r"#.*", "", (here / "domains.txt").read_text())
domains = sorted(set(text.split()) - skip)
# a parent domain already covers its subdomains
domains = [d for d in domains if not any(d != p and d.endswith("." + p) for p in domains)]

rules = [{"trigger": {"url-filter": r"^[^:]+://+([^:/]+\.)?" + re.escape(d).replace(r"\-", "-") + "[:/]", "load-type": ["third-party"]},
          "action": {"type": "block"}} for d in domains]
# WebKit's rule patterns have no "|", so alternatives are separate rules
for path in (r"^https?://[^/]+\.youtube\.com/pagead/",
             r"^https?://[^/]+\.youtube\.com/api/stats/ads",
             r"^https?://[^/]+\.youtube\.com/get_midroll_info",
             r"^https?://connect\.facebook\.net/.*/fbevents\.js",
             r"^https?://www\.facebook\.com/tr[/?]",
             r"^https?://www\.google\.com/adsense/",
             r"^https?://www\.google\.com/pagead/",
             r"^https?://t\.co/i/adsct"):
    rules.append({"trigger": {"url-filter": path, "resource-type": ["script", "image", "raw", "ping", "fetch"]}, "action": {"type": "block"}})

def hide(selectors, **scope):
    rules.append({"trigger": {"url-filter": ".*", **scope}, "action": {"type": "css-display-none", "selector": ", ".join(selectors)}})

# Empty boxes left behind on ordinary sites
hide(["ins.adsbygoogle", "[id^='google_ads_iframe']", "[id^='div-gpt-ad']", "[id^='taboola-']", ".taboola-container",
      ".OUTBRAIN", ".ob-widget", "[id^='ezoic-pub-ad']", ".adthrive-ad", ".mv-ad-box", "amp-ad", "[data-ad-slot][data-ad-client]",
      "[id^='carbonads']"], **{"unless-domain": ["*youtube.com"]})
# Ads inside YouTube's own pages: home feed, search, sidebar, masthead, player
hide(["ytd-rich-item-renderer:has(ytd-ad-slot-renderer)", "ytd-ad-slot-renderer", "ytd-in-feed-ad-layout-renderer", "#masthead-ad",
      "#player-ads", "ytd-companion-slot-renderer", "ytd-promoted-sparkles-web-renderer", "ytd-search-pyv-renderer", "ytd-display-ad-renderer",
      "ytd-banner-promo-renderer", "ytd-statement-banner-renderer", "ytd-engagement-panel-section-list-renderer[target-id='engagement-panel-ads']",
      "ytd-rich-section-renderer:has(ytd-statement-banner-renderer)",
      "tp-yt-paper-dialog:has(ytd-enforcement-message-view-model)", "ytm-promoted-sparkles-web-renderer", "ad-slot-renderer", ".ytp-ad-overlay-container"],
     **{"if-domain": ["*youtube.com", "*youtube-nocookie.com"]})
out = here.parent / "Blocker" / "blockerList.json"
out.write_text(json.dumps(rules, separators=(",", ":")))
print(f"{len(rules)} rules, {out.stat().st_size // 1024} KB")
