/* Client-side ad guard. Generated from data/ad-blocklist.json by
   scripts/build_adguard.py - edit the JSON and regenerate, not this file.
   Drops individual native-banner tiles that are streaming or piracy offers.
   Fails open: an unreadable tile or a thrown error leaves the tile alone. */
(function () {
  "use strict";
  var BLOCK = {
 "domains": [
  "putlocker.com",
  "123movies.com",
  "fmovies.to",
  "soap2day.to",
  "watchseries.com",
  "primewire.li",
  "thepiratebay.org",
  "1337x.to",
  "torrentgalaxy.to",
  "yts.mx",
  "eztv.re",
  "moviestowatch.tv"
 ],
 "terms": [
  "stream",
  "streaming",
  "live stream",
  "watch free",
  "watch now",
  "watch online",
  "watch hd",
  "watch football",
  "full hd",
  "free movie",
  "free movies",
  "hd movie",
  "hd movies",
  "free football",
  "free soccer",
  "free nba",
  "free streaming",
  "torrent",
  "putlocker",
  "123movies",
  "watch",
  "watch worldwide",
  "watch without signup",
  "without signup",
  "watch in hd",
  "football matches",
  "live in hd",
  "live hd",
  "hd live",
  "dating",
  "free dating",
  "dating site",
  "singles",
  "single girls",
  "single women",
  "single men",
  "local singles",
  "looking for love",
  "find love",
  "hookup",
  "hook up",
  "adult",
  "adults only",
  "webcam",
  "cam girls",
  "onlyfans",
  "escort",
  "porn",
  "sex",
  "nude",
  "nudes",
  "hot girls",
  "meet singles",
  "casino",
  "slots",
  "slot machine",
  "free spins",
  "jackpot",
  "betting",
  "sports betting",
  "poker",
  "roulette",
  "crypto casino",
  "lonely",
  "lonely tonight",
  "waiting for you",
  "waitng for you",
  "are you alone",
  "meet local",
  "local girls",
  "girls near you",
  "women near you",
  "men near you",
  "discreet",
  "no strings",
  "flirt",
  "flirting",
  "chat with her",
  "chat with him",
  "mature women",
  "sugar",
  "dating app",
  "find a date",
  "date tonight",
  "singles near",
  "gambling",
  "lottery",
  "lotteries",
  "bet",
  "bets",
  "sportsbook",
  "alcohol",
  "beer",
  "wine",
  "liquor",
  "whisky",
  "whiskey",
  "vodka",
  "champagne",
  "cigarette",
  "cigarettes",
  "vaping",
  "vape",
  "tobacco",
  "sexy",
  "adult dating"
 ]
};
  var state = { dropped: [], kept: 0, checked: 0 };
  window.__adGuard = state;

  var terms = (BLOCK.terms || []).map(function (t) {
    return new RegExp("\\b" + String(t).replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "\\b", "i");
  });
  var domains = (BLOCK.domains || []).map(function (d) { return String(d).toLowerCase(); });

  function hostOf(href) {
    if (!href) return "";
    var h = String(href).trim();
    if (h === "" || h === "//" || h === "#") return "";
    try {
      var u = new URL(h, location.href);
      if (u.protocol !== "http:" && u.protocol !== "https:") return "";
      return u.hostname.toLowerCase();
    } catch (e) { return ""; }
  }

  function blockedDomain(host) {
    if (!host) return "";
    for (var i = 0; i < domains.length; i++) {
      var d = domains[i];
      if (host === d || host.slice(-(d.length + 1)) === "." + d) return d;
    }
    return "";
  }

  function titleOf(tile) {
    var el = tile.querySelector('[class$="__title"]');
    return el && el.textContent ? el.textContent.trim() : "";
  }

  function linkOf(tile) {
    var a = tile.querySelector('a[class$="__link"]');
    return a ? (a.getAttribute("href") || "") : "";
  }

  function verdict(tile) {
    var host = hostOf(linkOf(tile));
    var d = blockedDomain(host);
    if (d) return "domain:" + d;
    var title = titleOf(tile);
    if (!title) return "";
    for (var i = 0; i < terms.length; i++) {
      if (terms[i].test(title)) return "term:" + terms[i].source;
    }
    return "";
  }

  function drop(tile, reason) {
    var rec = { at: new Date().toISOString(), reason: reason,
                title: titleOf(tile).slice(0, 120), host: hostOf(linkOf(tile)) };
    state.dropped.push(rec);
    if (window.console && console.info) console.info("[ad-guard] dropped tile", rec.reason, rec.title);
    try {
      if (tile.parentNode) tile.parentNode.removeChild(tile);
    } catch (e) {
      try { tile.style.display = "none"; } catch (e2) {}
    }
  }

  function sweep() {
    var tiles;
    try { tiles = document.querySelectorAll('[class$="__bn-container"]'); } catch (e) { return; }
    for (var i = 0; i < tiles.length; i++) {
      var t = tiles[i];
      if (t.getAttribute("data-adguard") === "checked") continue;
      state.checked++;
      try {
        var r = verdict(t);
        if (r) drop(t, r);
        else { state.kept++; t.setAttribute("data-adguard", "checked"); }
      } catch (e) { /* fail open */ }
    }
  }

  var timer = null;
  function schedule() {
    if (timer) return;
    timer = setTimeout(function () { timer = null; try { sweep(); } catch (e) {} }, 150);
  }

  try {
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", schedule);
    else schedule();
    new MutationObserver(schedule).observe(document.documentElement || document, { childList: true, subtree: true });
    setTimeout(schedule, 1500);
    setTimeout(schedule, 4000);
    setTimeout(schedule, 8000);
  } catch (e) { /* fail open */ }

  /* The banner fills the click URL in after render, so check it again on the way out. */
  document.addEventListener("click", function (ev) {
    try {
      var a = ev.target && ev.target.closest ? ev.target.closest('a[class$="__link"]') : null;
      if (!a) return;
      var host = hostOf(a.getAttribute("href"));
      var d = blockedDomain(host);
      if (!d) return;
      ev.preventDefault();
      ev.stopPropagation();
      state.dropped.push({ at: new Date().toISOString(), reason: "domain-click:" + d, title: "", host: host });
      if (window.console && console.info) console.info("[ad-guard] blocked click to", d);
    } catch (e) { /* fail open */ }
  }, true);
})();
