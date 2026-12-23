# 자체 틀 퀴즈에 '분류' 고르기 붙이기(2026-12-01, TODO: 난이도·분류 선택을 못 하는 퀴즈에 추가).
#   · 세계 수도 퀴즈: 대륙(유엔 지역 구분) 단추 7개. 그 대륙 나라만 내고 오답 보기도 같은 대륙에서 골라요.
#   · 초성 퀴즈: 20가지 분류(음식·동물…)를 고르기 상자로.
#   고른 분류는 저장하고, 등급과 함께 골라 문제가 4개보다 적으면 등급을 '전체'로 되돌려요. 최고 기록은 분류 '전체'일 때만 쌓아요.
#   여러 번 돌려도 같아요(/*CAT*/ 표시가 있으면 건너뜀). qlevel.py 가 마지막에 함께 실행해요.
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
MARK = "/*CAT*/"

# 수도 퀴즈 나라 순서는 대륙별로 묶여 있어요: 각 대륙의 첫 나라
CONT = [("대한민국", "🌏 아시아"), ("영국", "🌍 유럽"), ("이집트", "🌍 아프리카"), ("미국", "🌎 북·중앙아메리카"), ("콜롬비아", "🌎 남아메리카"), ("호주", "🌏 오세아니아")]


def rep(s, a, b, name):
    assert s.count(a) == 1, (name, a[:60], s.count(a))
    return s.replace(a, b)


def patch_capital(s):
    if MARK in s: return s
    s = rep(s, '<div class="seg" id="dir"', '<div class="chips" id="cts" role="group" aria-label="대륙" style="margin-top:6px"></div>\n  <div class="seg" id="dir"', "capital")
    first = ", ".join(f'"{c}"' for c, _ in CONT); names = ", ".join(f'"{n}"' for _, n in CONT)
    js = (MARK + f'\nconst CTN = ["🌐 전체", {names}], CTF = [{first}], CTK = "capital-cont-v1";\n'
          'const CTOF = (() => { const a = []; let k = 0; C.forEach((c, n) => { const j = CTF.indexOf(c[0]); if (j >= 0) k = j + 1; a[n] = k; }); return a; })();   // 나라 번호 → 대륙 번호(1~6)\n'
          'let ct = +ld(CTK) || 0; if (!(ct >= 0 && ct < CTN.length)) ct = 0;\n'
          'const inCt = n => !ct || CTOF[n] === ct;\n'
          'function renderCt() { $("cts").innerHTML = CTN.map((t, k) => `<button class="chip ${k === ct ? "on" : ""}" type="button" data-ct="${k}" aria-pressed="${k === ct}">${t}${k ? `<small> ${C.filter((c, n) => CTOF[n] === k).length}</small>` : ""}</button>`).join(""); }\n'
          '$("cts").addEventListener("click", e => { const b = e.target.closest("[data-ct]"); if (b) { ct = +b.dataset.ct; sv(CTK, ct); start(); } });\n')
    s = rep(s, "function start() {", js + "function start() {", "capital")
    s = rep(s, "renderLv(); qs = shuf(C.filter((c, n) => !lv || lvOf(n) === lv)).slice(0, 10).map(c => {\n    const a = dir ? fl(c[0]) : c[1], wrong = shuf(C.filter(x => x !== c)).slice(0, 3)",
            "if (lv && C.filter((c, n) => inCt(n) && lvOf(n) === lv).length < 4) lv = 0;   // 대륙+등급으로 문제가 너무 적으면 등급을 전체로\n  renderLv(); renderCt(); const PO = C.filter((c, n) => inCt(n));\n  qs = shuf(PO.filter(c => !lv || lvOf(C.indexOf(c)) === lv)).slice(0, 10).map(c => {\n    const a = dir ? fl(c[0]) : c[1], wrong = shuf(PO.filter(x => x !== c)).slice(0, 3)", "capital")
    s = rep(s, "let note = \"\"; if (score > best[dir]) {", "let note = \"\"; if (!ct && score > best[dir]) {", "capital")   # 최고 기록은 대륙 '전체'일 때만
    return s


def patch_chosung(s):
    if MARK in s: return s
    s = rep(s, '<div class="stats">', '<label class="ctsel" style="display:flex;align-items:center;gap:8px;margin:8px 0 0;font-size:.95rem">분류 <select id="cts" style="flex:1;font:inherit;padding:6px 8px;border-radius:10px;border:1px solid var(--line);background:var(--surface);color:var(--fg)"></select></label>\n  <div class="stats">', "chosung")
    js = (MARK + '\nconst CTL = [...new Set(ALL.map(x => x.cat))], CTK = "chosung-cat-v1";\n'
          'let ct = ld(CTK) || ""; if (ct && !CTL.includes(ct)) ct = "";\n'
          'function renderCt() { $("cts").innerHTML = `<option value="">전체 (${ALL.length})</option>` + CTL.map(c => `<option value="${c}" ${c === ct ? "selected" : ""}>${c} (${ALL.filter(x => x.cat === c).length})</option>`).join(""); }\n'
          '$("cts").addEventListener("change", e => { ct = e.target.value; sv(CTK, ct); start(); });\n')
    s = rep(s, "function start() {\n  renderLv(); qs = ALL.filter(x => !lv || x.l === lv)",
            js + "function start() {\n  if (lv && ALL.filter(x => (!ct || x.cat === ct) && x.l === lv).length < 4) lv = 0;   // 분류+등급으로 낱말이 너무 적으면 등급을 전체로\n  renderLv(); renderCt(); qs = ALL.filter(x => (!ct || x.cat === ct) && (!lv || x.l === lv))", "chosung")
    s = rep(s, "let note = \"\"; if (score > best) {", "let note = \"\"; if (!ct && score > best) {", "chosung")   # 최고 기록은 분류 '전체'일 때만
    return s


# 대륙·분류+등급으로 고른 문제가 10개보다 적을 때(예: 남아메리카 초급 5개) 마지막 문제 뒤에 오류가 나던 것 고침(2026-12-22 전체 검사):
#   한 판 문제 수를 10으로 박아 두지 않고 qs.length(최대 10)로 써요. 여러 번 돌려도 같아요.
ROUND_FIX = [('(i + 1) + "/10"', '(i + 1) + "/" + qs.length'), ("i === 9", "i === qs.length - 1"),
             ("<b>10문제 중 ${score}", "<b>${qs.length}문제 중 ${score}")]


def fix_round(s):
    for a, b in ROUND_FIX: s = s.replace(a, b)
    return s


def apply_all():
    for f, fn in [("capital-quiz.html", patch_capital), ("chosung-quiz.html", patch_chosung)]:
        p = os.path.join(R, f)
        h = open(p, encoding="utf-8", newline="").read(); crlf = "\r\n" in h; h = h.replace("\r\n", "\n")
        n = fix_round(fn(h))
        if n != h:
            if crlf: n = n.replace("\n", "\r\n")
            open(p, "w", encoding="utf-8", newline="").write(n); print("분류 고르기 넣음:", f)


if __name__ == "__main__":
    apply_all()
