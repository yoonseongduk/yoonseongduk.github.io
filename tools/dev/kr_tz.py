# 우리나라 시계 기준표(UTC와의 차이, 분)를 오늘의 운세(daily-fortune.html)에 넣어요(2026-12-01, TODO: 1954~61년 표준시·서머타임 반영).
#   자료: 파이썬에 들어 있는 세계 공용 시간대 자료(tz database, 공개 자료) Asia/Seoul. 1926~2076년, 하루 낮 12시 기준으로 바뀐 날만 적어요.
#   예: 1954-03-21 UTC+8:30(510분), 1961-08-10 UTC+9(540분), 1948~51·1955~60·1987~88 여름 서머타임(+60분).
#   화면은 이 표로 그날의 시진 시각 표시를 바꿔요(시진은 태양 시각 기준이라, 시계 시각 = 태양 시각 + (기준 − 510분)).
#   실행: py kr_tz.py  (여러 번 돌려도 같아요)
import re, os
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
z = ZoneInfo("Asia/Seoul"); runs = []; d = date(1926, 1, 1); prev = None
while d <= date(2076, 12, 31):
    off = int(datetime(d.year, d.month, d.day, 12, tzinfo=z).utcoffset().total_seconds() // 60)
    if off != prev: runs.append([d.year * 10000 + d.month * 100 + d.day, off]); prev = off
    d += timedelta(days=1)
blk = "/*TZK*/const TZK = " + str(runs).replace(" ", "") + ";/*/TZK*/"
p = os.path.join(R, "daily-fortune.html"); s = open(p, encoding="utf-8").read()
s = re.sub(r"/\*TZK\*/.*?/\*/TZK\*/", lambda m: blk, s, flags=re.S) if "/*TZK*/" in s else s.replace("function sajuOf(", blk + "\n// 그날의 시계 기준(UTC와의 차이, 분). 표에 없는 날은 UTC+9(540)\nfunction tzOff(y, m, d) { const k = y * 10000 + m * 100 + d; let o = 540; for (const [s0, v] of TZK) if (k >= s0) o = v; return o; }\nfunction sajuOf(", 1)
open(p, "w", encoding="utf-8").write(s); print("시계 기준 구간", len(runs), "개")
