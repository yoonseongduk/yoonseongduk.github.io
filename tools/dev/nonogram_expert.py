# 노노그램 🔥 초고수(20×20) 그림: 직접 그린 자세한 여러 색 그림. nonogram_pics.py 가 불러서 정답이 하나뿐인지 검사하고 화면에 넣어요.
# 그리는 방법: 20×20 빈 판(Canvas)에 타원·다각형·선·점을 색 글자로 칠한다. 풀 때는 색과 상관없이 '.' 이 아닌 칸이 모두 칠할 칸(실루엣),
# 완성하면 색이 그대로 보여요. 색 글자는 nonogram_pics.py 의 PAL(기본 11색 + 초고수용 R G l B N e v S Y)에 있어야 해요.
# 새 그림은 python3 nonogram_pics.py --montage 파일.png 로 눈으로 보고, 정답이 여러 개면 모양을 고치세요.
# 지금 그림 14개는 모두 정답이 하나이고 줄 논리만으로(추측 없이) 풀려요. 외따로 떨어진 한 칸(공기 방울·갈매기·김)은 정답이 여러 개가 되기 쉬우니 두 칸 이상으로 그려요.
import math

N = 20


class Canvas:
    def __init__(self):
        self.g = [["."] * N for _ in range(N)]

    def put(self, x, y, c):
        if 0 <= x < N and 0 <= y < N: self.g[y][x] = c

    def get(self, x, y):
        return self.g[y][x] if 0 <= x < N and 0 <= y < N else "."

    def fill(self, fn, c):  # fn(x, y) 가 참인 칸(칸 가운데 기준)을 c 로
        for y in range(N):
            for x in range(N):
                if fn(x + .5, y + .5): self.g[y][x] = c

    def ell(self, cx, cy, rx, ry, c, only=None):  # 타원. only = 이미 칠한 칸 위에만(무늬용)
        for y in range(N):
            for x in range(N):
                if ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 <= 1 and (only is None or self.g[y][x] != "."): self.g[y][x] = c

    def rect(self, x0, y0, x1, y1, c):  # 끝 칸 포함
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): self.put(x, y, c)

    def poly(self, pts, c):
        def inside(px, py):
            ins, j = False, len(pts) - 1
            for i in range(len(pts)):
                xi, yi = pts[i]; xj, yj = pts[j]
                if (yi > py) != (yj > py) and px < (xj - xi) * (py - yi) / (yj - yi) + xi: ins = not ins
                j = i
            return ins
        self.fill(inside, c)

    def line(self, x0, y0, x1, y1, c):
        k = max(abs(x1 - x0), abs(y1 - y0)) or 1
        for i in range(k + 1): self.put(round(x0 + (x1 - x0) * i / k), round(y0 + (y1 - y0) * i / k), c)

    def recolor(self, fn, c):  # 칠한 칸 중 fn 이 참인 칸만 색 바꾸기
        for y in range(N):
            for x in range(N):
                if self.g[y][x] != "." and fn(x, y, self.g[y][x]): self.g[y][x] = c

    def art(self, x0, y0, rows):  # 글자 그림 덧칠(' ' 은 건너뜀, '.' 은 지움)
        for dy, r in enumerate(rows):
            for dx, ch in enumerate(r):
                if ch != " ": self.put(x0 + dx, y0 + dy, ch)

    def rows(self):
        return ["".join(r) for r in self.g]


def strawberry():
    c = Canvas()
    def w(y): return 9.6 if 6 <= y <= 9 else (8.2 if y == 5 else 6.5 if y == 4 else max(.6, 9.6 - (y - 9) * .93))
    c.fill(lambda x, y: 4 <= y <= 19.5 and abs(x - 10) <= w(int(y)), "r")
    c.recolor(lambda x, y, ch: x + .5 - 10 > w(y) - 1.3 and y > 5, "R")     # 오른쪽 그늘
    c.recolor(lambda x, y, ch: (x + 2 * y) % 4 == 0 and y % 2 == 1 and 5 <= y <= 17 and ch == "r", "Y")  # 씨
    c.art(4, 5, ["  p", " pp", " p"])                                         # 반짝이
    c.art(3, 1, ["  G      G", "GGlG GGNG GlGG", " GGlGGlGGlGlG", "   GGGGGGGG"])  # 꼭지 잎
    c.art(9, 0, ["NN"])
    return "딸기", "🍓", c.rows()


def watermelon():
    c = Canvas()
    c.fill(lambda x, y: y >= 3 and ((x - 10) / 10) ** 2 + ((y - 3) / 15.5) ** 2 <= 1, "G")
    c.fill(lambda x, y: y >= 3 and ((x - 10) / 9) ** 2 + ((y - 3) / 14.3) ** 2 <= 1, "l")
    c.fill(lambda x, y: y >= 3 and ((x - 10) / 8.2) ** 2 + ((y - 3) / 13.3) ** 2 <= 1, "w")
    c.fill(lambda x, y: y >= 3 and ((x - 10) / 7.4) ** 2 + ((y - 3) / 12.4) ** 2 <= 1, "r")
    for x, y in [(5, 5), (9, 5), (14, 5), (7, 8), (12, 8), (15, 9), (9, 11), (6, 12), (13, 12), (10, 14)]: c.put(x, y, "k")
    c.recolor(lambda x, y, ch: ch == "r" and y == 3, "R")                     # 단면 윗줄
    c.recolor(lambda x, y, ch: ch == "G" and (x + y) % 3 == 0, "g")           # 껍질 줄무늬
    c.fill(lambda x, y: (x - 16.5) ** 2 + (y - 2.5) ** 2 <= 9, ".")            # 한 입 베어 문 자리(2026-12-23: 좌우 대칭이면 초고수가 너무 쉬움)
    return "수박 조각", "🍉", c.rows()


def mushroom():
    c = Canvas()
    c.fill(lambda x, y: y <= 10 and ((x - 10) / 10) ** 2 + ((y - 10.2) / 9.4) ** 2 <= 1, "r")
    c.recolor(lambda x, y, ch: y >= 8 and x + .5 > 15.5, "R")
    for cx, cy, r in [(6, 4.5, 1.6), (12.5, 3.2, 1.3), (14.8, 7.3, 1.4), (9.8, 7.6, 1.5), (3.2, 8.4, 1.1)]:
        c.fill(lambda x, y, cx=cx, cy=cy, r=r: (x - cx) ** 2 + (y - cy) ** 2 <= r * r and y <= 10, "w")
    c.rect(1, 10, 18, 10, "e")                                                 # 갓 아래 주름
    c.rect(6, 11, 13, 17, "w"); c.rect(12, 11, 13, 17, "Y"); c.rect(6, 11, 13, 11, "e")
    c.art(5, 17, ["l  wwwwwwww  l"])
    c.art(0, 18, ["g  gl  gggggggggg l g", "gGgggGgggggggggGgggg"])
    return "빨간 버섯", "🍄", c.rows()


def penguin():
    c = Canvas()
    c.ell(10, 11.2, 6.6, 8.2, "k")
    c.ell(10, 5, 5, 4.6, "k")
    c.ell(10, 12.5, 4.3, 6.3, "w", only=True)
    c.ell(7.8, 5.6, 1.6, 2, "w", only=True); c.ell(12.2, 5.6, 1.6, 2, "w", only=True)
    c.put(8, 5, "k"); c.put(11, 5, "k")
    c.art(9, 7, ["oo", "o"])                                                   # 부리
    c.art(9, 8, [" o"])
    c.poly([(3.6, 9), (1, 15.5), (3.8, 15)], "k"); c.poly([(15.6, 9.2), (18.6, 3.4), (20, 4.6), (17.2, 12.4)], "k")   # 날개(오른쪽은 들어 올려 인사, 2026-12-23 비대칭)
    c.art(5, 18, ["ooo    ooo", "oooo  oooo"])                                 # 발
    c.recolor(lambda x, y, ch: ch == "w" and 8 <= y <= 9, "Y")                 # 가슴 노란빛
    c.recolor(lambda x, y, ch: ch == "k" and x >= 16, "S")
    return "펭귄", "🐧", c.rows()


def owl():
    c = Canvas()
    c.ell(10, 9.5, 7.6, 8.5, "n")
    c.poly([(2.6, 0.5), (6.5, 3.5), (3.3, 4.5)], "n"); c.poly([(17.4, 0.5), (13.5, 3.5), (16.7, 4.5)], "n")   # 귀깃
    c.ell(10, 12.5, 4.5, 4.8, "e", only=True)                                  # 배
    c.recolor(lambda x, y, ch: ch == "e" and (x + y) % 3 == 0 and y % 2 == 0, "n")
    c.ell(4.2, 11, 2.2, 5.2, "N", only=True); c.ell(15.8, 11, 2.2, 5.2, "N", only=True)   # 날개
    for cx in (6.5, 13.5):
        c.ell(cx, 6, 3, 3, "w", only=True); c.ell(cx, 6, 2, 2, "y", only=True); c.ell(cx, 6, 1, 1, "k", only=True)
    c.art(9, 8, ["oo", "o"])
    c.rect(0, 18, 19, 18, "N"); c.rect(16, 17, 19, 17, "N"); c.put(19, 16, "g"); c.put(18, 16, "g")
    c.art(6, 17, ["ooo  ooo"])                                                 # 발
    c.rect(1, 19, 2, 19, "N")
    return "부엉이", "🦉", c.rows()


def cat():
    c = Canvas()
    c.ell(10, 11, 8.6, 7.2, "o")
    c.poly([(2, 0.3), (8, 5), (2.3, 8)], "o"); c.poly([(18, 0.3), (12, 5), (17.7, 8)], "o")   # 귀
    c.poly([(3, 2.2), (6.4, 5.4), (3.2, 6.8)], "p"); c.poly([(17, 2.2), (13.6, 5.4), (16.8, 6.8)], "p")
    c.art(8, 4, [" R R", "RoR"])                                               # 이마 줄무늬
    c.art(4, 9, ["lll", "lkl", "lll"]); c.art(13, 9, ["lll", "lkl", "lll"])   # 눈
    c.art(9, 12, ["pp", " k"]); c.art(8, 14, ["kkkk"])
    c.art(0, 12, ["SSS", "", "SS"]); c.art(17, 12, ["SSS", "", " SS"])        # 수염
    c.art(5, 14, ["w", "ww"]); c.art(14, 14, [" w", "ww"])
    c.ell(10, 16.5, 4, 2.2, "w", only=True)                                    # 턱
    c.recolor(lambda x, y, ch: ch == "o" and y in (7, 8) and x in (3, 4, 15, 16), "R")   # 줄무늬
    c.art(11, 0, ["pp  pp", "ppppp", "pp  pp"])                                 # 오른쪽 귀 리본(2026-12-23 비대칭)
    c.recolor(lambda x, y, ch: ch == "p" and y <= 2 and x >= 11 and x <= 16 and (x, y) in [(13, 1), (14, 1)], "R")
    return "고양이 얼굴", "🐱", c.rows()


def sunflower():
    c = Canvas()
    cx, cy = 10, 7.5
    def petal(x, y):
        dx, dy = x - cx, y - cy; r = math.hypot(dx, dy); a = math.atan2(dy, dx)
        return r <= 5.2 + 2.2 * abs(math.cos(6 * a))
    c.fill(lambda x, y: y < 15 and petal(x, y), "y")
    c.recolor(lambda x, y, ch: math.hypot(x + .5 - cx, y + .5 - cy) > 6.2, "o")
    c.fill(lambda x, y: math.hypot(x - cx, y - cy) <= 3.6, "N")
    c.recolor(lambda x, y, ch: ch == "N" and (x + y) % 2 == 0, "n")
    c.rect(9, 14, 10, 19, "G")
    c.poly([(9, 16.5), (3, 13), (5, 17.5)], "g"); c.poly([(11, 15.5), (17, 12.5), (15.5, 16.5)], "g")
    c.line(5, 15, 8, 16, "G")
    return "해바라기", "🌻", c.rows()


def lighthouse():
    c = Canvas()
    c.poly([(8, 2.4), (0, 0.6), (0, 3.4), (8, 3.6)], "Y"); c.poly([(12, 2.4), (20, 1), (20, 5.2), (12, 3.6)], "Y")   # 불빛
    c.poly([(7.2, 19.5), (8.4, 5), (11.6, 5), (12.8, 19.5)], "w")
    c.recolor(lambda x, y, ch: (y // 3) % 2 == 0 and y >= 6, "r")
    c.rect(7, 4, 12, 4, "k"); c.rect(8, 2, 11, 3, "y"); c.put(8, 2, "k"); c.put(11, 2, "k")
    c.art(8, 0, [" RR", "RRRR"])
    pass   # 불빛
    c.art(9, 9, ["c"]); c.art(10, 13, ["c"])                                   # 창문
    c.art(1, 6, ["kk kk", "  k"]); c.art(14, 9, ["kk kk", "  k"])              # 갈매기
    rock = Canvas(); rock.art(3, 15, ["  SSS", " SSSSSS", "SSSSSSSSS"]); rock.art(12, 15, ["  SS", " SSSS", "SSSSSS"])
    for y in range(N):
        for x in range(N):
            if rock.g[y][x] != "." and c.g[y][x] == ".": c.g[y][x] = "S"
    c.rect(0, 18, 19, 19, "b")
    c.recolor(lambda x, y, ch: ch == "b" and (x + 2 * y) % 5 == 0, "c")
    return "등대", "🗼", c.rows()


def mountains():
    c = Canvas()
    c.poly([(-1, 16), (7, 2), (15, 16)], "s"); c.poly([(8, 16), (14.5, 6), (21, 16)], "s")
    c.recolor(lambda x, y, ch: (x + .5 > 7 and x < 11) or x + .5 > 14.5, "S")     # 오른쪽 비탈 그늘
    c.fill(lambda x, y: 2 < y < 6 and abs(x - 7) < (y - 2) * .58 + .2, "w")
    c.fill(lambda x, y: 6 < y < 8.6 and abs(x - 14.5) < (y - 6) * .66 + .2, "w")
    c.ell(17.5, 2.5, 2.1, 2.1, "y")
    c.ell(2.5, 2, 2.6, 1.2, "w")
    c.fill(lambda x, y: y >= 12.5 + 1.4 * math.sin(x / 3.2) and y < 17, "g")
    c.recolor(lambda x, y, ch: ch == "g" and (x * 7 + y * 3) % 6 == 0, "G")
    c.art(2, 10, [" G", "GGG", "GGG", " N"]); c.art(16, 11, [" G", "GGG", " N"])
    c.rect(0, 17, 19, 19, "c"); c.recolor(lambda x, y, ch: ch == "c" and y >= 18 and (x + y) % 3, "b")
    return "산과 호수", "🏔️", c.rows()


def butterfly():
    c = Canvas()
    for s in (-1, 1):
        c.ell(10 + s * 5, 6, 4.8, 5.6, "v")
        c.ell(10 + s * 4.3, 14, 3.6, 4, "b")
        c.ell(10 + s * 5.5, 5.5, 2.4, 2.8, "o", only=True)
        c.ell(10 + s * 5.5, 5.5, 1.1, 1.2, "Y", only=True)
        c.ell(10 + s * 4.6, 14.5, 1.6, 1.8, "c", only=True)
    c.recolor(lambda x, y, ch: ch in "vb" and (math.hypot(x + .5 - 10, y + .5 - 10) > 8.4), "k")
    c.rect(9, 3, 10, 17, "k"); c.art(7, 0, ["k    k", " k  k", "  kk"])
    c.art(13, 0, ["kk", " k"])                                                 # 오른쪽 더듬이 끝 말림(2026-12-23 비대칭)
    c.art(0, 15, [" pp", "pyyp", "pyyp", " pp", "  g"])                         # 왼쪽 아래 꽃
    return "나비", "🦋", c.rows()


def fish():
    c = Canvas()
    c.ell(9, 10, 7.4, 5.4, "o")
    c.poly([(15, 10), (19.8, 5), (19.8, 15)], "o")                             # 꼬리
    c.poly([(6, 5.2), (11, 1.8), (13, 5.4)], "o"); c.poly([(8, 14.6), (11, 17.6), (12, 14.8)], "o")   # 지느러미
    c.recolor(lambda x, y, ch: x in (5, 11), "w"); c.recolor(lambda x, y, ch: x in (4, 6, 10, 12) and 4 <= y <= 16, "k")
    c.recolor(lambda x, y, ch: x >= 17, "R")
    c.put(3, 8, "k"); c.put(2, 11, "R")
    c.art(1, 1, ["cc", "cc", "", " c"])                                        # 공기 방울
    return "줄무늬 물고기", "🐠", c.rows()


def turtle():
    c = Canvas()
    c.ell(9, 9, 7, 5.6, "G")
    c.rect(2, 9, 16, 10, "G")
    for cx, cy in [(9, 6), (5.2, 7.5), (12.8, 7.5), (7, 10), (11, 10)]:
        c.ell(cx, cy, 1.5, 1.2, "l", only=True)
    c.rect(1, 11, 17, 11, "Y")
    c.ell(18, 8.5, 1.9, 1.9, "e"); c.put(18, 8, "k"); c.art(16, 9, ["ee"])     # 머리
    c.art(3, 12, ["ee", "ee"]); c.art(13, 12, ["ee", "ee"])                    # 다리
    c.art(0, 10, ["e"])
    c.rect(0, 15, 19, 15, "g"); c.art(0, 14, ["  g    g   g    g  "]); c.rect(0, 16, 19, 19, "n")
    c.recolor(lambda x, y, ch: ch == "n" and (x * 3 + y) % 5 == 0, "N")
    c.art(15, 17, ["oo", "oo"])                                                # 돌멩이
    return "거북이", "🐢", c.rows()


def pineapple():
    c = Canvas()
    c.ell(10, 13.5, 6, 6.3, "y")
    c.recolor(lambda x, y, ch: (x + y) % 3 == 0 or (x - y) % 3 == 0, "o")
    c.recolor(lambda x, y, ch: ((x + y) % 3 == 0 and (x - y) % 3 == 0), "n")
    for pts in [[(10, 0), (9, 7.5), (11, 7.5)], [(6.5, 1.5), (8.5, 7.6), (10, 7)], [(13.5, 1.5), (11.5, 7.6), (10, 7)],
                [(4, 4), (8, 7.8), (9, 7)], [(16, 4), (12, 7.8), (11, 7)]]:
        c.poly(pts, "G")
    c.recolor(lambda x, y, ch: ch == "G" and x in (9, 10) and y < 6, "g")
    c.recolor(lambda x, y, ch: ch == "G" and y == 7, "g")
    return "파인애플", "🍍", c.rows()


def mug():
    c = Canvas()
    c.rect(3, 8, 14, 18, "b")
    c.rect(3, 8, 14, 8, "B"); c.rect(4, 9, 13, 9, "N")
    c.ell(15.5, 13, 3.4, 3.6, "B"); c.ell(15.5, 13, 1.6, 1.8, ".")             # 손잡이(가운데 구멍)
    c.rect(3, 8, 14, 18, "b"); c.rect(3, 8, 14, 8, "S"); c.rect(4, 8, 13, 8, "N")
    c.recolor(lambda x, y, ch: ch == "b" and x == 13, "B")
    c.art(5, 11, ["wwwwwww", "wwrwrww", "wrrrrrw", "wwrrrww", "wwwrwww", "wwwwwww"])   # 하트 무늬
    c.rect(2, 19, 16, 19, "S")
    c.art(4, 0, ["  s", " ss   s", " s   ss", " ss  s", "  s  ss", "      s"])     # 김
    return "따뜻한 차", "☕", c.rows()


ALL = [strawberry, watermelon, mushroom, penguin, owl, cat, sunflower, lighthouse, mountains, butterfly, fish, turtle, pineapple, mug]


def pics():
    out = []
    for f in ALL:
        nm, e, rows = f()
        assert len(rows) == N and all(len(r) == N for r in rows), nm
        out.append((nm, e, rows))
    return out
