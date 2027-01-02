"""img_maker_lab(GPT 원본·라벨·구조도·프롬프트)과 로컬 Qwen 결과를 장면별로 짝지어 자료와 웹페이지를 만든다."""
import collections, csv, glob, html, json, os, re, shutil, sys
from PIL import Image
SRC, NEW, OLD, PROMPTS = sys.argv[1:5]   # img_maker_lab 폴더, 큰 그림 폴더, 줄인 그림 폴더, prompts.json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J = lambda *p: os.path.join(R, *p); DAY = "2026-12-27"
CH = ["haru", "sia", "moa", "teacher"]; KO = dict(haru="하루", sia="시아", moa="모아", teacher="작화선생")
PRIVATE = set()                       # 비공개로 둘 장면. o029, o038, o062, o231은 2026-12-29에 다시 그려 공개함(redraw16.json)
MIXED = {"o001_sia", "o030_teacher", "o114_sia", "o114_moa", "o242_sia", "o242_teacher", "o052_teacher", "o069_teacher", "o099_teacher", "o110_teacher", "o122_teacher", "o244_teacher", "o205_teacher"}   # 다른 캐릭터의 머리 장식이 섞인 그림
D = json.load(open(PROMPTS, encoding="utf-8"))
RE = json.load(open(J("tools/redraw16.json"), encoding="utf-8"))   # 글자나 상표를 빼고 다시 그린 16장. 큰 그림 폴더에도 다시 그린 그림을 넣어야 함
for k, d in D.items():
    x = RE.get(k.split("_", 1)[1])
    if x: d.update(prompt=x["prompt"], seed=x["seed"])
for d in ("originals/gpt", "originals/qwen21", "assets/thumb/gpt", "assets/thumb/qwen21", "labels/gpt", "structure/gpt", "prompts/gpt", "prompts/qwen21", "data/scene"): os.makedirs(J(d), exist_ok=True)
WORD = lambda t: t.replace("\uce78막이 사무실", "낮은 벽으로 나눈 사무실")
def put(src, dst, th, copy=False):
    m = Image.open(src).convert("RGB")
    if copy: shutil.copyfile(src, dst)
    else: m.save(dst, "WEBP", quality=90)
    size = m.size; m.thumbnail((360, 540)); m.save(th, "WEBP", quality=80); return size
G = {os.path.basename(f)[:-5].split("_")[0]: f for f in glob.glob(os.path.join(SRC, "originals", DAY, "o*.webp"))}
L = {r[0]: r for r in csv.reader(open(os.path.join(SRC, "labels/original", DAY, "index.csv"), encoding="utf-8-sig"))}; L = {k: [WORD(v) for v in r] for k, r in L.items()}; HEAD = L["파일"]
GP = {}
for l in open(os.path.join(SRC, "prompts/original", DAY, "prompts.jsonl"), encoding="utf-8"):
    x = json.loads(l)
    if x["key"].startswith("o"): GP[x["key"]] = x
def outfit(p):
    t = next((s for s in p.split("\n") if s.startswith("Outfit:")), "")
    if "Raise the neckline" in t or "design a new outfit" in t: return "다른 옷으로 바꾸거나 목선을 올림"
    return "참고 그림의 옷 유지" if "use the garments" in t else "일상복으로 바꿈" if "do not use the clothes" in t else "평범한 길이로 바꿈"
loc = collections.defaultdict(dict)
for k in D: p = k.split("_"); loc[p[1]]["_".join(p[2:])] = k
rows, lp, cards, cnt = [], [], [], collections.Counter()
for o in sorted(G):
    gid = os.path.basename(G[o])[:-5]; who = gid.split("_")[1:]; put(G[o], J("originals/gpt", gid + ".webp"), J("assets/thumb/gpt", gid + ".webp"), True)
    lab = json.load(open(os.path.join(SRC, "labels/original", DAY, gid + ".json"), encoding="utf-8")); lab = json.loads(WORD(json.dumps(lab, ensure_ascii=False))); lab["image"] = f"originals/gpt/{gid}.webp"; json.dump(lab, open(J("labels/gpt", gid + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    st = sorted(os.listdir(os.path.join(SRC, "structure", DAY, gid))); shutil.copytree(os.path.join(SRC, "structure", DAY, gid), J("structure/gpt", gid), dirs_exist_ok=True)
    of = outfit(GP[gid]["steps"][0]["prompt"]); many = len(who) > 1; loc_c = {}
    for c in (["_".join(who)] if many else CH):
        k = loc[o][c]; d = D[k]; name = f"{o}_{c}"; pub = o not in PRIVATE; size = None
        if pub:
            f = os.path.join(NEW, k + ".webp"); big = os.path.exists(f)
            size = put(f if big else os.path.join(OLD, k + ".jpg"), J("originals/qwen21", name + ".webp"), J("assets/thumb/qwen21", name + ".webp"), big); cnt["큰 그림" if big else "줄인 그림"] += 1
        else: cnt["비공개"] += 1
        ref = "_".join(who) + ".png" if many else None
        rec = {"id": name, "scene": o, "character": c.split("_"), "image": f"originals/qwen21/{name}.webp" if pub else None, "public": pub, "size_now": size, "size_drawn": d.get("wh"), "model": "Qwen-Image-2.1 (int8)", "writer": "qwen3-vl:8b-instruct", "lora": None, "steps": 25, "cfg": 1.0, "seed": d.get("seed"), "text_from": "샘플을 다시 읽어 씀" if d.get("from") == "reread" else "다른 캐릭터의 글을 고쳐 씀" if d.get("from") else "샘플을 읽고 씀", "prompt": d["prompt"], "note": "다른 캐릭터의 머리 장식이 섞임" if name in MIXED else ""}
        if name in RE: rec["redrawn"] = {q: RE[name][q] for q in ("date", "changed", "picked", "why", "prompt_before")}
        lp.append(rec); loc_c[c] = rec
    l = L[gid]; gp = GP[gid]
    json.dump({"gpt": gp["steps"], "structure": st, "label": dict(zip(HEAD[1:11], l[1:11])), "local": {c: {"prompt": r["prompt"], "seed": r["seed"], "text_from": r["text_from"], **({"redrawn": f"{r['redrawn']['date']} 다시 그림: {r['redrawn']['changed']}"} if "redrawn" in r else {})} for c, r in loc_c.items()}}, open(J("data/scene", o + ".json"), "w", encoding="utf-8"), ensure_ascii=False)
    rows.append([o, "여러 사람 1:1" if many else "한 사람 1:4", gid] + ([f"{o}_{'_'.join(who)}"] + [""] * 3 if many else [f"{o}_{c}" for c in CH]) + ["공개" if o not in PRIVATE else "로컬 비공개(글자·상표)", of, "같음" if of == "참고 그림의 옷 유지" else "다름", l[6], l[7]])
    cards.append(dict(o=o, g=gid, who="·".join(KO[c] for c in who), gc=who[0], many=many, pub=o not in PRIVATE, t=l[6], b=l[7], shot=l[2], hgt=l[3], of=of, c=list(loc_c), mix=[c for c, r in loc_c.items() if r["note"]]))
csvw = lambda p, h, r: csv.writer(open(J(p), "w", encoding="utf-8-sig", newline="")).writerows([h] + r)
csvw("pairs.csv", ["장면", "짝", "GPT 원본", "로컬 하루(여러 사람이면 한 장)", "로컬 시아", "로컬 모아", "로컬 작화선생", "공개", "GPT에 준 옷 지시", "로컬과 옷 조건", "동작", "배경"], rows)
csvw("labels/gpt/index.csv", HEAD, [L[c["g"]] for c in cards])
open(J("prompts/gpt/prompts.jsonl"), "w", encoding="utf-8").writelines(json.dumps(GP[c["g"]], ensure_ascii=False) + "\n" for c in cards)
open(J("prompts/qwen21/prompts.jsonl"), "w", encoding="utf-8").writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in lp)
E_ = html.escape
def cell(c, x):
    n = f"{c['o']}_{x}"; nm = "·".join(KO[z] for z in x.split("_"))
    if not c["pub"]: return f'<div class="no" data-c="{x}"><p>비공개<br><small>글자나 상표가<br>나온 장면</small></p><b>{nm}</b></div>'
    return f'<button class="p" data-o="{c["o"]}" data-c="{x}"><img loading="lazy" src="assets/thumb/qwen21/{n}.webp" alt="{E_(c["t"])}, 로컬 Qwen이 그린 {nm}"><b>{nm}</b></button>'
def row(c):
    g = f'<button class="p g" data-o="{c["o"]}" data-c="gpt"><img loading="lazy" src="assets/thumb/gpt/{c["g"]}.webp" alt="{E_(c["t"])}, GPT가 그린 {c["who"]}"><b>GPT · {c["who"]}</b></button>'
    return f'<section class="r{" many" if c["many"] else ""}" id="{c["o"]}" data-g="{c["gc"]}" data-s="{c["shot"]}" data-f="{"1" if c["of"] == "참고 그림의 옷 유지" else "0"}" data-t="{E_(" ".join([c["o"], c["t"], c["b"]]))}"><h3><a href="#{c["o"]}">{c["o"]}</a> {E_(c["t"])} <small>{E_(c["b"])}</small></h3><div class="x">{g}<div class="q">{"".join(cell(c, x) for x in c["c"])}</div></div></section>'
one = [c for c in cards if not c["many"]]; many = [c for c in cards if c["many"]]; npub = cnt["큰 그림"] + cnt["줄인 그림"]; shots = sorted({c["shot"] for c in one})
keep = sum(c["of"] == "참고 그림의 옷 유지" for c in cards)
N = dict(scenes=len(cards), one=len(one), many=len(many), local=len(lp), pub=npub, priv=cnt["비공개"], big=cnt["큰 그림"], small=cnt["줄인 그림"], keep=keep, diff=len(cards) - keep, mix=len(MIXED), redrawn=len(RE)); json.dump(N, open(J("data/counts.json"), "w"), indent=1)
T = open(J("tools/page.html"), encoding="utf-8").read()
for k, v in dict(N, rows="\n".join(map(row, one)), rows_many="\n".join(map(row, many)), shots="".join(f"<option>{s}</option>" for s in shots)).items(): T = T.replace("{{" + k + "}}", f"{v:,}" if isinstance(v, int) else v)
open(J("index.html"), "w", encoding="utf-8").write(T); print(N, collections.Counter(c["of"] for c in cards))

import subprocess, sys; subprocess.run([sys.executable, J("tools/build_manga.py")], check=True)  # 만화 대시보드 · 펼쳐보기
