# 세계 수도 퀴즈·국기 퀴즈에 「🗺️ 구글 지도에서 보기」 붙이기(2026-12-02 사용자 요청). 여러 번 돌려도 같아요. qlevel.py 가 마지막에 함께 실행.
#   · capital-quiz: 문제마다 나라·수도(c)를 기억하게 고치고(지도 단추가 씀) map-link.js 를 넣어요.
#   · flag-quiz: map-link.js 만 넣어요(정답 = 나라 이름).
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
TAG = '<script src="map-link.js"></script>'
def apply_all():
    for f in ["capital-quiz.html", "flag-quiz.html"]:
        p = os.path.join(R, f); h = open(p, encoding="utf-8", newline="").read(); n = h
        if f == "capital-quiz.html":
            a = "return { q: dir ? c[1] : fl(c[0]), a, opts: shuf([a, ...wrong]) };"
            if a in n: n = n.replace(a, "return { q: dir ? c[1] : fl(c[0]), a, opts: shuf([a, ...wrong]), c };   // c: 지도 단추용 [나라, 수도]", 1)
        if f == "flag-quiz.html":   # 틀린 보기는 정답과 같은 종류에서만(나라 이름 문제에 🇬🇧 같은 국기 그림 보기가 섞이던 것, 2026-12-02 발견)
            a = ".filter(v => true)"
            b = "shuf(D.filter(x => x !== d && x[1] !== d[1] && (!d[3] || x[3] === d[3]))"
            if b in n and "/*SAMEKIND*/" not in n: n = n.replace(b, "shuf(D.filter(x => x !== d && x[1] !== d[1] && /*SAMEKIND*/ /[가-힣]/.test(x[1]) === /[가-힣]/.test(d[1]) && (!d[3] || x[3] === d[3]))", 1)
        if TAG not in n:
            k = n.rindex("</body>"); n = n[:k] + TAG + "\n" + n[k:]
        if n != h: open(p, "w", encoding="utf-8", newline="").write(n); print("지도 단추 넣음:", f)
if __name__ == "__main__": apply_all()
