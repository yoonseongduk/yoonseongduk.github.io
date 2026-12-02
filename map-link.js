/* 🗺️ 구글 지도에서 보기(2026-12-02 사용자 요청: 나라·수도 위치를 지도로 확인) — 세계 수도 퀴즈·국기 퀴즈.
   정답을 고른 뒤에만 보기 아래에 단추를 보여 주고, 누르면 구글 지도(공식 지도 주소 형식 maps/search/?api=1, 키 필요 없음)가 앱 밖(새 창·지도 앱)에서 열려요.
   누르기 전에는 아무 데도 접속하지 않아요(앱 안에 지도를 넣지 않음). 만드는 곳: tools/dev/maplink_custom.py */
(function () {
  "use strict";
  if (typeof window.pick !== "function") return;
  var url = function (q) { return "https://www.google.com/maps/search/?api=1&query=" + encodeURIComponent(q); };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var st = document.createElement("style");
  st.textContent = ".maplk{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:10px 0 0;font-size:.88rem}.maplk a{display:inline-block;padding:6px 12px;border-radius:999px;border:1px solid rgba(127,127,127,.45);color:inherit;text-decoration:none}.maplk small{opacity:.7;width:100%}";
  document.head.appendChild(st);
  function clear() { document.querySelectorAll(".maplk").forEach(function (x) { x.remove(); }); }
  function info() {   // 지금 문제의 [나라, 국기, 수도]
    var x = qs[i];
    if (x && x.c) return [x.c[0], (typeof fl === "function" ? fl(x.c[0]).split(" ")[0] : ""), x.c[1]];   // 세계 수도 퀴즈
    if (x && x.d) {   // 국기 퀴즈: [국기 그림, 나라 이름] 또는 ["영국의 국기는 어느 것일까요?", 🇬🇧, …]
      if (/[가-힣]/.test(x.d[1])) return [x.d[1], x.d[0], ""];
      var m = /^(.+?)의 국기는/.exec(x.d[0]); return m ? [m[1], x.d[1], ""] : null;
    }
    return null;
  }
  var op = window.pick, os = window.show;
  if (typeof os === "function") window.show = function () { clear(); return os.apply(this, arguments); };
  window.pick = function (k) {
    var was = typeof locked !== "undefined" && locked, r = op.apply(this, arguments);
    try {
      if (was) return r; var n = info(), o = document.getElementById("opts"); if (!n || !o) return r; clear();
      var box = document.createElement("div"); box.className = "maplk";
      box.innerHTML = "🗺️ 구글 지도에서 보기" +
        '<a href="' + url(n[0]) + '" target="_blank" rel="noopener">' + (n[1] ? esc(n[1]) + " " : "") + esc(n[0]) + "</a>" +
        (n[2] ? '<a href="' + url(n[2] + " " + n[0]) + '" target="_blank" rel="noopener">📍 ' + esc(n[2]) + "</a>" : "") +
        "<small>누르면 앱 밖에서 구글 지도가 열려요(인터넷 필요).</small>";
      o.parentNode.insertBefore(box, o.nextSibling);
    } catch (e) {}
    return r;
  };
})();
