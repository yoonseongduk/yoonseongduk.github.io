/* 💬 의견 보내기 — 위쪽 칩 메뉴(공용 위쪽 줄 스크립트)·시작 화면 아래 링크에서 열려요. 처음 누를 때만 이 파일을 불러와요.
   앱이 스스로 보내는 것은 없어요. 사람이 「카카오톡으로 보내기」를 누르면 폰의 공유 창(Web Share)이 떠서 카카오톡 → 가족 단톡방을 고르고,
   공유 창이 없는 곳(PC 브라우저 등)에서는 글을 복사해 두고 단톡방에 붙여 넣으라고 안내해요. 카카오 SDK·서버 없음.
   보내는 글: 종류 + 내용 + (화면 이름·파일, 앱 릴리스 번호, 기기 짧은 번호, 날짜, 이름(지울 수 있음))
   쓰다 만 글은 localStorage "fg-feedback-draft-v1" = {k: 종류, t: 내용, n: 이름} 에 두고, 보내기·복사가 되면 지워요.
   다른 화면도 window.fgFeedback.share(글) 로 같은 방법(공유 → 안 되면 복사)을 쓸 수 있어요(예: 신고한 퀴즈 문제 화면). */
(function () {
  if (window.fgFeedback) return;
  var INVITE = "https://invite.kakao.com/tc/CD63jo71aB", DK = "fg-feedback-draft-v1";
  var KINDS = [["bug", "🐞 고장·이상함"], ["want", "💡 바라는 점"], ["good", "😊 좋았던 점"], ["etc", "기타"]];
  var rel = "";
  function ld() { try { var v = JSON.parse(localStorage.getItem(DK)); return v && typeof v === "object" ? v : {}; } catch (e) { return {}; } }
  function sv(v) { try { localStorage.setItem(DK, JSON.stringify(v)); } catch (e) {} }
  function clr() { try { localStorage.removeItem(DK); } catch (e) {} }
  function jp(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function now() { var d = new Date(); return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()) + " " + pad(d.getHours()) + ":" + pad(d.getMinutes()); }
  function file() { var f = location.pathname.split("/").pop() || "index.html"; return /\.html$/.test(f) ? f : "index.html"; }
  function title() { var t = (document.title || "").trim(); return /^index\.html$/.test(file()) ? "시작 화면" : (t || file()); }
  function who() { var P = window.fgPerson, n = ""; try { n = P ? P.player() : ""; } catch (e) {} if (!n) { var m = jp("family-me-v1"); n = typeof m === "string" ? m : ""; } return n; }
  function dev() { var D = window.fgDevice; try { return D ? "#" + D.short() : ""; } catch (e) { return ""; } }
  function loadScript(src, cb) { var s = document.createElement("script"); s.src = src; s.onload = s.onerror = function () { cb(); }; document.head.appendChild(s); }
  function getRel(cb) {
    if (rel) return cb(rel);
    fetch("data/release-notes.json").then(function (r) { return r.json(); }).then(function (j) { rel = Array.isArray(j) && j[0] && j[0].ver ? String(j[0].ver) : ""; cb(rel); }).catch(function () { cb(""); });
  }
  function infoLines(name) {
    return ["화면: " + title() + " (" + file() + ")", "버전: " + (rel || "알 수 없음"), "기기: " + (dev() || "알 수 없음"), "날짜: " + now()].concat(name ? ["이름: " + name] : []);
  }
  function compose(k, t, name) {
    var kk = KINDS.filter(function (x) { return x[0] === k; })[0] || KINDS[3];
    return "[가족 미니 게임 의견] " + kk[1] + "\n" + t.trim() + "\n\n— 같이 보내는 정보 —\n" + infoLines(name).join("\n");
  }
  // 글 보내기: 공유 창 → (없거나 안 되면) 복사. 결과 "shared" | "copied" | "cancel" | "fail"
  function copy(t) {
    function old() { var ta = document.createElement("textarea"); ta.value = t; ta.setAttribute("readonly", ""); ta.style.cssText = "position:fixed;left:-9999px;top:0"; document.body.appendChild(ta); ta.select(); var ok = false; try { ok = document.execCommand("copy"); } catch (e) {} ta.remove(); return ok ? "copied" : "fail"; }
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(t).then(function () { return "copied"; }, function () { return old(); });
    return Promise.resolve(old());
  }
  function share(t) {
    if (navigator.share) {
      return Promise.resolve().then(function () { return navigator.share({ text: t }); }).then(function () { return "shared"; }, function (e) { return e && e.name === "AbortError" ? "cancel" : copy(t); });
    }
    return copy(t);
  }
  function resultText(r) {
    return r === "shared" ? "보냈어요. 고마워요! 카카오톡 단톡방에 글이 올라갔는지 확인해 주세요."
      : r === "copied" ? "복사했어요. 카카오톡 단톡방에 붙여 넣어 주세요."
      : r === "cancel" ? "보내기를 취소했어요. 쓴 글은 그대로 남아 있어요."
      : "복사가 안 돼요. 위 글을 길게 눌러 직접 복사해 주세요.";
  }

  var CSS = "#fg-fb{--fb-bg:var(--surface,#fff);--fb-fg:var(--fg,#1c2233);--fb-mu:var(--muted,#5b6275);--fb-li:var(--line,#ccd);--fb-so:var(--soft,#eef1f8);--fb-ac:#fee500;--fb-acf:#191600;" +
    "position:fixed;inset:0;z-index:99998;background:rgba(0,0,0,.5);display:flex;align-items:flex-end;justify-content:center;padding:12px;font:600 .95rem/1.45 system-ui,sans-serif}" +
    "@media (prefers-color-scheme:dark){#fg-fb{--fb-bg:var(--surface,#1e2230);--fb-fg:var(--fg,#e8ecf8);--fb-mu:var(--muted,#a0a8c0);--fb-li:var(--line,#39405a);--fb-so:#262c42}}" +
    "@media (min-width:600px){#fg-fb{align-items:center}}" +
    "#fg-fb [hidden]{display:none!important}" +
    "#fg-fb .fb-box{width:100%;max-width:460px;max-height:calc(100dvh - 24px);overflow:auto;background:var(--fb-bg);color:var(--fb-fg);border:1px solid var(--fb-li);border-radius:18px;padding:16px;box-shadow:0 10px 36px rgba(0,0,0,.35);box-sizing:border-box}" +
    "#fg-fb *{box-sizing:border-box}" +
    "#fg-fb h2{margin:0 0 8px;font-size:1.15rem}" +
    "#fg-fb fieldset{border:0;margin:0 0 10px;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:6px}" +
    "#fg-fb legend{padding:0;margin-bottom:6px;font-weight:800}" +
    "#fg-fb .fb-k{display:flex;align-items:center;gap:6px;padding:9px 10px;border:1px solid var(--fb-li);border-radius:12px;cursor:pointer;min-width:0}" +
    "#fg-fb .fb-k:has(input:checked){border-color:var(--fb-fg);background:var(--fb-so)}" +
    "#fg-fb .fb-k input{margin:0;accent-color:var(--fb-fg)}" +
    "#fg-fb label.fb-l{display:block;font-weight:800;margin:6px 0 4px}" +
    "#fg-fb textarea,#fg-fb input[type=text]{width:100%;font:500 1rem/1.4 system-ui,sans-serif;color:var(--fb-fg);background:var(--fb-bg);border:1px solid var(--fb-li);border-radius:12px;padding:10px}" +
    "#fg-fb textarea{min-height:110px;resize:vertical}" +
    "#fg-fb .fb-info{margin:10px 0;padding:8px 10px;border-radius:12px;background:var(--fb-so);color:var(--fb-mu);font-size:.8rem;white-space:pre-wrap;overflow-wrap:anywhere}" +
    "#fg-fb .fb-note{color:var(--fb-mu);font-size:.8rem;margin:4px 0 0}" +
    "#fg-fb .fb-row{display:flex;gap:8px;align-items:center;margin-top:8px}" +
    "#fg-fb .fb-btn{display:flex;align-items:center;justify-content:center;gap:6px;width:100%;min-height:46px;padding:10px 12px;border-radius:14px;border:1px solid var(--fb-li);background:var(--fb-bg);color:var(--fb-fg);font:800 1rem/1.2 system-ui,sans-serif;text-decoration:none;cursor:pointer}" +
    "#fg-fb .fb-go{background:var(--fb-ac);color:var(--fb-acf);border-color:var(--fb-ac);margin-top:4px}" +
    "#fg-fb .fb-x{width:auto;min-height:40px;padding:6px 12px;font-size:.9rem}" +
    "#fg-fb .fb-msg{min-height:1.2em;margin:8px 0 0;font-weight:800}" +
    "#fg-fb button:focus-visible,#fg-fb a:focus-visible,#fg-fb input:focus-visible,#fg-fb textarea:focus-visible{outline:3px solid #3b82f6;outline-offset:2px}";

  var back = null;
  function close() { var o = document.getElementById("fg-fb"); if (o) o.remove(); document.removeEventListener("keydown", onKey, true); if (back && back.focus) try { back.focus(); } catch (e) {} back = null; }
  function onKey(e) { if (e.key === "Escape") { e.preventDefault(); close(); } }
  function el(tag, attrs, txt) { var x = document.createElement(tag); for (var k in attrs) x.setAttribute(k, attrs[k]); if (txt != null) x.textContent = txt; return x; }

  function open() {
    if (document.getElementById("fg-fb")) return;
    if (!document.getElementById("fg-fb-css")) { var st = el("style", { id: "fg-fb-css" }); st.textContent = CSS; document.head.appendChild(st); }
    back = document.activeElement;
    var d = ld(), name0 = typeof d.n === "string" ? d.n : who();
    var ov = el("div", { id: "fg-fb" }), box = el("div", { "class": "fb-box", role: "dialog", "aria-modal": "true", "aria-labelledby": "fg-fb-h" });
    ov.appendChild(box);
    ov.addEventListener("click", function (e) { if (e.target === ov) close(); });
    var top = el("div", { "class": "fb-row" }); top.style.cssText = "margin:0 0 4px;justify-content:space-between";
    var h = el("h2", { id: "fg-fb-h", tabindex: "-1" }, "💬 의견 보내기"); h.style.margin = "0";
    var x = el("button", { type: "button", "class": "fb-btn fb-x", "aria-label": "닫기" }, "✕ 닫기"); x.onclick = close;
    top.appendChild(h); top.appendChild(x); box.appendChild(top);
    box.appendChild(el("p", { "class": "fb-note" }, "고장 난 곳, 바라는 점, 좋았던 점을 가족 카카오톡 단톡방으로 보내 주세요. 앱이 스스로 보내는 것은 없고, 아래 보내기 단추를 눌렀을 때만 보내져요."));
    var fs = el("fieldset"); fs.appendChild(el("legend", {}, "어떤 의견인가요?"));
    KINDS.forEach(function (k, i) {
      var lb = el("label", { "class": "fb-k" }), r = el("input", { type: "radio", name: "fg-fb-k", value: k[0] });
      if ((d.k || "bug") === k[0]) r.checked = true;
      lb.appendChild(r); lb.appendChild(document.createTextNode(k[1])); fs.appendChild(lb);
    });
    box.appendChild(fs);
    box.appendChild(el("label", { "class": "fb-l", "for": "fg-fb-t" }, "내용"));
    var ta = el("textarea", { id: "fg-fb-t", maxlength: "1500", placeholder: "예) 블록 쌓기에서 줄이 지워지지 않아요. / 퀴즈에 동물 문제가 더 있으면 좋겠어요." });
    ta.value = typeof d.t === "string" ? d.t : ""; box.appendChild(ta);
    box.appendChild(el("label", { "class": "fb-l", "for": "fg-fb-n" }, "이름 (안 적어도 돼요)"));
    var nm = el("input", { id: "fg-fb-n", type: "text", maxlength: "20", autocomplete: "off" }); nm.value = name0; box.appendChild(nm);
    var inf = el("div", { "class": "fb-info", "aria-live": "polite" }); box.appendChild(inf);
    var go = el("button", { type: "button", "class": "fb-btn fb-go" }, "💬 카카오톡으로 보내기"); box.appendChild(go);
    var msg = el("p", { "class": "fb-msg", role: "status" }); box.appendChild(msg);
    var inv = el("a", { href: INVITE, target: "_blank", rel: "noopener noreferrer", "class": "fb-btn" }, "👥 단톡방 들어가기"); inv.style.marginTop = "8px"; box.appendChild(inv);
    box.appendChild(el("p", { "class": "fb-note" }, "단톡방에 아직 안 들어갔다면 처음 한 번만 눌러 들어가 주세요(앱 밖에서 카카오톡이 열려요). 그다음부터는 위 보내기 단추만 누르면 돼요."));

    function kind() { var c = box.querySelector("input[name=fg-fb-k]:checked"); return c ? c.value : "bug"; }
    function paint() { inf.textContent = "같이 보내는 정보\n" + infoLines(nm.value.trim()).join("\n"); }
    function save() { sv({ k: kind(), t: ta.value, n: nm.value }); paint(); }
    box.addEventListener("input", save); box.addEventListener("change", save);
    go.onclick = function () {
      if (!ta.value.trim()) { msg.textContent = "내용을 먼저 적어 주세요."; ta.focus(); return; }
      save(); go.disabled = true;
      share(compose(kind(), ta.value, nm.value.trim())).then(function (r) {
        go.disabled = false; msg.textContent = resultText(r);
        if (r === "shared" || r === "copied") { clr(); ta.value = ""; }
      });
    };
    paint();
    getRel(paint);
    if (!window.fgDevice) loadScript("device.js", paint);
    document.body.appendChild(ov);
    document.addEventListener("keydown", onKey, true);
    // 대화 상자 안에서만 Tab 이 돌도록
    box.addEventListener("keydown", function (e) {
      if (e.key !== "Tab") return;
      var f = Array.prototype.filter.call(box.querySelectorAll("button,a[href],input,textarea"), function (n) { return !n.disabled && n.offsetParent !== null && !(n.type === "radio" && !n.checked); });
      if (!f.length) return; var a = f[0], z = f[f.length - 1];
      if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); } else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
    });
    h.focus(); // 폰에서 자판이 바로 튀어나오지 않게 제목에 먼저 초점
  }
  window.fgFeedback = { open: open, close: close, share: share, copy: copy, resultText: resultText, compose: compose, INVITE: INVITE };
})();
