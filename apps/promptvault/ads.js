/* Ads for promptvault: Adsterra native banner, site id approved 18 Dec 2026.
   Format is native banner only - no pop-under, no social bar, no interstitial,
   and adult ads are off on the account. One unit per page.
   The house banners further down the page are not ads: they are our own cards. */
window.APP_ADS = { enabled: true, network: "adsterra" /* ON 19 Dec by his decision: category block declined, gambling/dating creative may serve */, key: "e887e56257ced82ec0356b53979217e1" };
(function () {
  var cfg = window.APP_ADS;
  var slot = document.getElementById("ad-top");
  document.querySelectorAll(".ad-slot").forEach(function (el) {
    if (el === slot) el.dataset.on = cfg.enabled ? "1" : "0";
  });
  if (!cfg.enabled || !slot || !cfg.key) return;
  var holder = document.createElement("div");
  holder.id = "container-" + cfg.key;
  slot.appendChild(holder);
  var s = document.createElement("script");
  s.async = true;
  s.setAttribute("data-cfasync", "false");
  s.setAttribute("fetchpriority", "high");
  s.src = "https://bauval.org/21/" + cfg.key;
  s.onerror = function () { slot.dataset.on = "0"; };
  slot.appendChild(s);
})();
