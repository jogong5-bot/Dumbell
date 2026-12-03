"""예전 계정 저장소(4ynz8h6hzd-oss/Dumbell)의 기록을 새 저장소(jogong5-bot/Dumbell) data 브랜치로 합친다.

사용: python scripts/merge_data.py [--dry]
- 두 저장소의 data 브랜치에서 data.json(운동)·food.json(식단)을 받아 id 기준으로 합침
  (같은 id면 u(수정 시각)·ts가 더 최근인 쪽, deleted는 합집합, 삭제된 id는 뺌).
- 합치기 전 원본 4개를 backup/ 폴더(날짜시각)에 저장 → 되돌리려면 그 파일을 다시 올리면 됨.
- 결과를 새 저장소 data 브랜치에 커밋(GitHub API, gh 로그인 사용). 출력은 요약만.
"""
import base64, datetime, json, os, subprocess, sys

OLD, NEW, BR = "4ynz8h6hzd-oss/Dumbell", "jogong5-bot/Dumbell", "data"
LISTS = {"data.json": ["sets"], "food.json": ["foods", "weights"]}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def gh(*args, inp=None):
    r = subprocess.run(["gh", "api", *args], input=inp, capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise SystemExit(f"gh 실패: {' '.join(args[:2])}: {r.stderr.strip()}")
    return json.loads(r.stdout)


def get(repo, path):
    j = gh(f"repos/{repo}/contents/{path}?ref={BR}")
    return json.loads(base64.b64decode(j["content"]).decode("utf-8")), j["sha"]


def stamp(x):
    return max(x.get("u") or 0, x.get("ts") or 0)


def merge(old, new, keys):
    out = dict(new)
    newer = old if (old.get("updated") or "") > (new.get("updated") or "") else new
    for k, v in newer.items():  # 설정·메모 등 목록 아닌 값은 더 최근 파일 것
        if k not in keys and k != "deleted":
            out[k] = v
    dele = sorted(set(old.get("deleted") or []) | set(new.get("deleted") or []))
    out["deleted"] = dele
    dset, report = set(dele), {}
    for k in keys:
        by = {}
        for x in (new.get(k) or []) + (old.get(k) or []):
            if x.get("id") in dset:
                continue
            if x["id"] not in by or stamp(x) > stamp(by[x["id"]]):
                by[x["id"]] = x
        out[k] = sorted(by.values(), key=lambda x: (x.get("date") or "", x.get("ts") or 0))
        report[k] = (len(new.get(k) or []), len(old.get(k) or []), len(out[k]))
    return out, report


def main():
    dry = "--dry" in sys.argv
    bdir = os.path.join(ROOT, "backup", datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
    os.makedirs(bdir, exist_ok=True)
    for path, keys in LISTS.items():
        o, _ = get(OLD, path)
        n, sha = get(NEW, path)
        for tag, d in (("old", o), ("new", n)):
            with open(os.path.join(bdir, f"{tag}_{path}"), "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False, indent=1)
        m, rep = merge(o, n, keys)
        m["updated"] = max(o.get("updated") or "", n.get("updated") or "")
        line = ", ".join(f"{k} 새{a}+옛{b}→{c}" for k, (a, b, c) in rep.items())
        if m == n:
            print(f"{path}: 바뀐 것 없음 ({line})")
            continue
        if dry:
            print(f"{path}: (시험) {line}")
            continue
        body = json.dumps(m, ensure_ascii=False, indent=1)
        gh("-X", "PUT", f"repos/{NEW}/contents/{path}", "--input", "-", inp=json.dumps({
            "message": f"예전 계정 기록 합치기 · {path}", "branch": BR, "sha": sha,
            "content": base64.b64encode(body.encode("utf-8")).decode()}))
        print(f"{path}: 합쳐 올림 ({line})")
    print(f"백업: {bdir}")


if __name__ == "__main__":
    main()
