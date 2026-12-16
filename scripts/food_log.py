"""채팅(디스코드)으로 말한 음식·몸무게를 Fool 앱 기록(data 브랜치 food.json)에 바로 넣는다.

앱은 열 때·돌아올 때 food.json을 받아 id 기준으로 합치므로, 여기서 넣은 줄이 앱에 그대로 보임.
되돌리기: undo <id> (앱과 같은 deleted 목록에 넣음). 모든 변경은 data 브랜치 커밋으로 남아 이전 상태로 되돌릴 수 있음.

사용 (출력은 요약만):
  python scripts/food_log.py add '[{"name":"김치찌개","amt":"1인분","kcal":450,"p":25,"c":20,"f":28}]' [--date 2026-12-05] [--at 13:20]
  python scripts/food_log.py weight 66.5 [--date ...] [--at 07:30]
  python scripts/food_log.py today [--date ...]       # 그날 먹은 것·합계·몸무게
  python scripts/food_log.py find 버거                 # 예전에 적은 같은 음식 값(추정할 때 우선 사용)
  python scripts/food_log.py undo <id> [<id> ...]
"""
import base64, datetime, json, random, string, subprocess, sys, time

REPO, BR, PATH = "jogong5-bot/Dumbell", "data", "food.json"
KST = datetime.timezone(datetime.timedelta(hours=9))
if sys.stdout: sys.stdout.reconfigure(encoding="utf-8")


def gh(args, inp=None):
    r = subprocess.run(["gh", "api", *args], input=inp, capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout, r.stderr


def pull():
    code, out, err = gh([f"repos/{REPO}/contents/{PATH}?ref={BR}"])
    if code:
        raise SystemExit("받기 실패: " + err.strip())
    j = json.loads(out)
    return json.loads(base64.b64decode(j["content"]).decode("utf-8")), j["sha"]


def doc_text(d):
    """앱의 docText()와 같은 모양(음식 1개 = 1줄)으로 씀."""
    d["updated"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")
    fs = sorted(d.get("foods", []), key=lambda x: (x["ts"], x["id"]))
    ws = sorted(d.get("weights", []), key=lambda x: x["date"])
    block = lambda a: ("\n" + ",\n".join("    " + json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in a) + "\n  ") if a else ""
    head = {k: v for k, v in d.items() if k not in ("foods", "weights", "deleted")}
    return ("{\n" + ",\n".join(f"  {json.dumps(k)}: {json.dumps(v, ensure_ascii=False, separators=(',', ':'))}" for k, v in head.items())
            + f',\n  "foods": [{block(fs)}],\n  "weights": [{block(ws)}],\n  "deleted": {json.dumps(d.get("deleted", []), separators=(",", ":"))}\n}}\n')


def change(fn, msg):
    """받기 → 고치기 → 올리기. 앱이 동시에 올려 충돌(409)나면 다시 받아서 재시도."""
    for _ in range(3):
        d, sha = pull()
        res = fn(d)
        body = json.dumps({"message": msg, "content": base64.b64encode(doc_text(d).encode("utf-8")).decode(), "branch": BR, "sha": sha})
        code, out, err = gh(["-X", "PUT", f"repos/{REPO}/contents/{PATH}", "--input", "-"], inp=body)
        if not code:
            return res
        if "409" not in err and "422" not in err:
            raise SystemExit("올리기 실패: " + err.strip())
        time.sleep(1)
    raise SystemExit("올리기 실패: 충돌이 계속 남")


def uid():
    return format(int(time.time() * 1000), "x")[-8:] + "".join(random.choices(string.ascii_lowercase + string.digits, k=5))


def arg(name, default=None):
    a = sys.argv
    return a[a.index(name) + 1] if name in a else default


def when():
    """--date / --at → (날짜, ts). 오늘이고 --at 없으면 지금, 다른 날이면 20:00(앱과 같음)."""
    now = datetime.datetime.now(KST)
    day = arg("--date", now.strftime("%Y-%m-%d"))
    at = arg("--at")
    if at:
        h, m = map(int, at.split(":"))
        t = datetime.datetime.strptime(day, "%Y-%m-%d").replace(hour=h, minute=m, tzinfo=KST)
    elif day == now.strftime("%Y-%m-%d"):
        t = now
    else:
        t = datetime.datetime.strptime(day, "%Y-%m-%d").replace(hour=20, tzinfo=KST)
    return day, int(t.timestamp() * 1000)


def summary(d, day):
    fs = [x for x in d["foods"] if x["date"] == day and x.get("src") not in ("fast", "under")]
    w = next((x for x in d["weights"] if x["date"] == day), None)
    tot = {k: round(sum(x.get(k, 0) for x in fs), 1) for k in ("kcal", "p", "c", "f")}
    print(f"[{day}] 몸무게 {w['kg'] if w else '안 잼'} · 먹은 것 {len(fs)}개 · {tot['kcal']:g} kcal (단백질 {tot['p']:g} · 탄수 {tot['c']:g} · 지방 {tot['f']:g} g)")
    for x in fs:
        hm = datetime.datetime.fromtimestamp(x["ts"] / 1000, KST).strftime("%H:%M")
        print(f"  {hm} {x['name']} {x.get('amt', '')} {x['kcal']:g}kcal  id={x['id']}")
    # 최근 7일 중 기록한 날 평균(참고용, 앱의 목표 kcal 계산은 앱에서)
    days = {}
    for x in d["foods"]:
        if x.get("src") not in ("fast", "under") and x["date"] < day:
            days[x["date"]] = days.get(x["date"], 0) + x["kcal"]
    last = sorted(days)[-7:]
    if last:
        print(f"  참고: 최근 기록일 {len(last)}일 평균 {round(sum(days[k] for k in last) / len(last)):g} kcal")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "add":
        items = json.loads(sys.argv[2])
        day, ts = when()
        now = int(time.time() * 1000)
        rows = []
        for i, it in enumerate(items):
            r = {"id": uid(), "date": day, "ts": ts + i, "name": str(it["name"])[:60]}
            if it.get("amt"):
                r["amt"] = str(it["amt"])[:40]
            for k in ("kcal", "p", "c", "f"):
                v = float(it.get(k, 0))
                if v < 0:
                    raise SystemExit(f"{k} 음수 불가")
                r[k] = int(v) if v == int(v) else round(v, 1)
            r.update(src="ai", u=now)
            rows.append(r)
        def fn(d):
            d.setdefault("foods", []).extend(rows)
            return d
        d = change(fn, f"식단 기록 {day} · 채팅으로 음식 {len(rows)}개")
        print("넣음: " + ", ".join(f"{r['name']} {r['kcal']:g}kcal" for r in rows))
        summary(d, day)
    elif cmd == "weight":
        kg = round(float(sys.argv[2]), 1)
        if not 20 <= kg <= 300:
            raise SystemExit("몸무게 범위 밖")
        day, ts = when()
        now = int(time.time() * 1000)
        def fn(d):
            old = [x for x in d.get("weights", []) if x["date"] == day]
            d["weights"] = [x for x in d.get("weights", []) if x["date"] != day]
            d["deleted"] = sorted(set(d.get("deleted", [])) | {x["id"] for x in old})
            d["weights"].append({"id": uid(), "date": day, "kg": kg, "u": now, "t": ts})
            return d
        d = change(fn, f"식단 기록 {day} · 채팅으로 몸무게 {kg}")
        print(f"넣음: 몸무게 {kg}kg")
        summary(d, day)
    elif cmd == "today":
        d, _ = pull()
        summary(d, when()[0])
    elif cmd == "find":
        d, _ = pull()
        q = sys.argv[2]
        hit = [x for x in d["foods"] if q in x["name"]][-8:]
        for x in hit:
            print(f"{x['date']} {x['name']} {x.get('amt', '')} {x['kcal']:g}kcal p{x['p']:g} c{x['c']:g} f{x['f']:g}")
        if not hit:
            print("예전 기록 없음")
    elif cmd == "undo":
        ids = set(sys.argv[2:])
        def fn(d):
            d["deleted"] = sorted(set(d.get("deleted", [])) | ids)
            gone = [x for x in d["foods"] if x["id"] in ids] + [x for x in d["weights"] if x["id"] in ids]
            d["foods"] = [x for x in d["foods"] if x["id"] not in ids]
            d["weights"] = [x for x in d["weights"] if x["id"] not in ids]
            return gone
        gone = change(fn, f"식단 기록 · 채팅으로 {len(ids)}개 지움")
        print("지움: " + (", ".join(x.get("name", f"몸무게 {x.get('kg')}") for x in gone) or "해당 id 없음"))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
