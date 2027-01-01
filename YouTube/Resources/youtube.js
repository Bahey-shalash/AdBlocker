// Runs in the page before any YouTube code. Ads come from the same servers as
// the videos, so they can't be blocked by address. Instead:
//  1. Videos are requested with a playback parameter for which YouTube schedules
//     no ads. Opening a video page gets it from watch.json (as "pp" in the
//     address), moving between videos gets it here.
//  2. Any ad fields that still arrive are removed before the player reads them.
//     That alone would work too, but YouTube then holds the video back for most
//     of the length of the missing ad, so 1 is what keeps it fast.
//  3. If an ad still starts, it is skipped to its end.
// No timers and no DOM observers: nothing runs while a video plays.
(() => {
  'use strict';
  const off = () => window[Symbol.for('adblocker-off')] === true; // set by off.js
  const NO_ADS = 'eAFgAQ==';
  const AD_KEYS = ['adPlacements', 'adSlots', 'playerAds', 'adBreakHeartbeatParams'];

  const pruneOne = (o) => {
    if (!o || typeof o !== 'object') return;
    for (const k of AD_KEYS) if (k in o) delete o[k];
    if (o.playerResponse) pruneOne(o.playerResponse);
  };
  const prune = (o) => {
    if (off()) return o;
    try {
      if (Array.isArray(o)) { if (o.length < 9) o.forEach(pruneOne); }
      else if (o && typeof o === 'object') {
        pruneOne(o);
        if (Array.isArray(o.entries)) // Shorts feed
          o.entries = o.entries.filter((e) => !e?.command?.reelWatchEndpoint?.adClientParams?.isAd);
      }
    } catch {}
    return o;
  };

  // Player data embedded in the page. If it has ads, watch.json didn't run (for
  // example right after installing), so ask once more for the page without them.
  const reopen = (v) => {
    if (off() || top !== window || location.pathname !== '/watch' || !(v?.adPlacements || v?.adSlots)) return;
    const u = new URL(location.href);
    if (u.searchParams.get('pp') === NO_ADS) return;
    u.searchParams.set('pp', NO_ADS);
    location.replace(u);
  };
  let initial;
  Object.defineProperty(window, 'ytInitialPlayerResponse', {
    configurable: true, enumerable: true,
    get: () => initial,
    set: (v) => { reopen(v); initial = prune(v); },
  });

  // Player data fetched later
  const wrap = (obj, name, make) => { obj[name] = new Proxy(obj[name], { apply: make }); };
  wrap(JSON, 'parse', (f, self, args) => prune(Reflect.apply(f, self, args)));
  wrap(Response.prototype, 'json', (f, self, args) => Reflect.apply(f, self, args).then(prune));

  // Player requests
  wrap(JSON, 'stringify', (f, self, args) => {
    try {
      const b = args[0];
      const r = b?.playerRequest || b; // get_watch nests it, player doesn't
      const c = r?.playbackContext?.contentPlaybackContext;
      // Clips keep their start and end in the same field, so leave those alone
      if (c && !off() && b.context?.client?.clientName === 'WEB' && !c.currentUrl?.startsWith('/clip/')) r.params = NO_ADS;
    } catch {}
    return Reflect.apply(f, self, args);
  });

  // Safety net
  const skip = (e) => {
    const v = e.target;
    if (off() || v.tagName !== 'VIDEO' || !v.closest('.ad-showing')) return;
    if (v.duration > 0 && isFinite(v.duration)) { v.muted = true; v.currentTime = v.duration; }
    document.querySelector('.ytp-skip-ad-button, .ytp-ad-skip-button-modern, .ytp-ad-skip-button')?.click();
  };
  for (const t of ['loadedmetadata', 'playing']) document.addEventListener(t, skip, true);
})();
