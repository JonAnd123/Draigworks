/* Theme choice: "warm" (Draigworks cream/crimson, default), "dark" (Draig dark) or "light" (Cymru colours).
   Remembered per login. Pages without theme stylesheets (app.html, practiceplan.html) keep their own look. */
(function () {
  var CC = window.CC = window.CC || {};
  var DEF = window.CC_DEFAULT_THEME || "light";
  var LINKS = { warm: "cc-theme-warm-css", dark: "cc-theme-css" };
  function el(id) { return document.getElementById(id); }
  function any() { return !!(el(LINKS.warm) || el(LINKS.dark)); }
  function apply(th) {
    if (th !== "warm" && th !== "dark" && th !== "light") th = DEF;
    if (!any()) th = "light";               /* pages without theme stylesheets stay light */
    if (th === "warm" && !el(LINKS.warm)) th = "light";
    if (th === "dark" && !el(LINKS.dark)) th = "light";
    document.documentElement.setAttribute("data-theme", th);
    Object.keys(LINKS).forEach(function (k) { var l = el(LINKS[k]); if (l) l.media = k === th ? "all" : "not all"; });
    if (any()) { try { localStorage.setItem("cc_theme_pref2", th); } catch (e) {} }
    return th;
  }
  CC.theme = {
    available: function () { return any(); },
    options: function () { return ["warm", "dark", "light"].filter(function (k) { return k === "light" || el(LINKS[k]); }); },
    current: function () { return document.documentElement.getAttribute("data-theme") || DEF; },
    apply: apply,
    /* after sign-in: use the saved choice for this user, else the default */
    load: function () {
      return CC.api.getTheme().then(function (t) { apply(t || DEF); }, function () { apply(DEF); });
    },
    set: function (th) { apply(th); return CC.api.setTheme(th); },
    reset: function () { apply(DEF); }
  };
  var last = null; try { if (any()) last = localStorage.getItem("cc_theme_pref2"); } catch (e) {}
  apply(last || DEF);
})();
