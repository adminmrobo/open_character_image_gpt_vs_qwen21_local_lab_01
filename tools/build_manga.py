# index.html에 표지 아래 다섯 단계, 만화 대시보드(1 방법 · 4 주의할 점), 찾기 안내를 넣고 원래 설명은 펼쳐보기로 감싼다.
#   python3 tools/build_manga.py   (몇 번 돌려도 같다. build.py가 마지막에 이것을 부른다)
import json, os
import manga_kit as K
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = json.load(open(f"{ROOT}/data/counts.json"))
TXT = {k: [v] for k, v in {
"s1": "같은 캐릭터 그림 주기", "s2": "같은 장면 보여 주기", "s3": f"GPT가 {N['scenes']}장 그리기", "s4": "로컬이 네 명씩 그리기", "s5": "나란히 놓고 견주기",
"a1": "두 화가에게 똑같은 캐릭터 그림을 줬어.",
"a2": "장면도 같아요. 비 오는 수국 골목, 투명 우산!",
"a3": "GPT 역할! 샘플을 보고 바로 그려요.",
"a4": "로컬 역할! 샘플을 보고 글로 적은 다음, 그 글로 그려요.",
"a5": "GPT는 한 장, 로컬은 인물만 바꿔 네 장이에요!",
"a6": "주황 테두리 두 장을 견주면 GPT와 로컬의 차이가 보여. 로컬 네 장끼리 견주면 인물에 따른 차이가 보이지.",
"m1": "움직이는 구조도와 실제 입력",
"c1": "잠깐! 견주기 전에 네 가지만 기억해 줘.",
"c2": "받은 글이 달라요. 글로 옮기다 빠진 것이 있을 수 있어요.",
"c3": "바지 길이가 달라요. GPT는 긴바지, 로컬은 반바지 그림을 받았어요.",
"c4": "화면 범위도 달라요. 로컬은 거의 모두 전신으로 읽었어요.",
"c5": f"옷 지시가 다른 장면이 {N['diff']}개! 옷은 ‘옷 조건이 같은 장면만’ 골라서 봐요.",
"m4": "항목별 자세한 설명과 표",
"g0": "아래에서 장면을 찾아 보세요. 그림을 누르면 실제로 쓴 글도 볼 수 있어요!",
"g1": "장면 찾기|번호, 동작, 배경으로 찾아요", "g2": "주황 테두리 견주기|GPT와 로컬이 그린 같은 인물이에요", "g3": "그림 누르기|크게 보고, 실제로 쓴 글을 읽어요",
}.items()}
CSS = "<style>" + K.TIDY + """
html body{background:#fff}body .bd{display:block;background:none;color:#6b6670;padding:0;margin:6px 0 0}body .bd b{color:#c2410c}body .bd i{color:#2b6cb0}
body .sec>h2{font-size:22px;margin-top:44px}body .sec>h2 .no-{width:auto;height:auto;background:none;color:#c8553d;font-size:22px;margin-right:10px;padding:0}
body .sy>div{background:#f6f5f3;border-color:transparent}body .ep{background:#fff;box-shadow:0 0 0 100vmax #fff}body .fl{background:rgba(255,255,255,.96);border-top:1px solid #e7e5e1;border-bottom:1px solid #e7e5e1}
</style>"""
WHO = [("haru", "하루"), ("sia", "시아"), ("moa", "모아"), ("teacher", "작화선생")]

def main():
    k = K.Kit(TXT, "ko", "assets/manga"); t = k.t; p = f"{ROOT}/index.html"; s = K.strip(open(p, encoding="utf-8").read())
    g = "assets/thumb/gpt/o125_sia.webp"; l = lambda c: f"assets/thumb/qwen21/o125_{c}.webp"
    box = ' style="outline:3px solid #e8590c;outline-offset:3px;border-radius:5px"'
    hot = lambda x: x.replace('<figure class="zfg">', f'<figure class="zfg"{box}>')
    locs = "".join((hot if c == "sia" else str)(k.fig(l(c), n, "l")) for c, n in WHO)
    m1 = k.board(
        k.pn(1, "w5", "a1", "doctor_E07", '<div class="zpr zq2">' + "".join(k.img(f"refs/qwen21/{c}_face.webp", "sq") for c, _ in WHO) + "</div>"),
        k.pn(2, "w7 f", "a2", "moa_E08", k_slip(k, "투명 우산을 들고 걸어옴", "베이지 카디건, 꽃무늬 치마", "비에 젖은 길과 수국")),
        k.pn(3, "w6", "a3", "jupanbot_E12", f'<div class="zpr" style="max-width:190px">{k.fig(g, "GPT · 시아", "g")}</div>'),
        k.pn(4, "w6", "a4", "jupanbot_E07", f'<div class="zpr" style="grid-template-columns:1fr auto 1fr;align-items:center"><div class="zslip"><i>▬▬▬▬</i><i>▬▬▬</i><i>▬▬▬▬▬</i></div><b>→</b>{k.fig(l("sia"), "로컬 · 시아", "l")}</div>'),
        k.pn(5, "w12 hero", "a5", "haru_E04", f'<div class="zpr" style="grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;padding-right:6px">{hot(k.fig(g, "GPT · 시아", "g"))}{locs}</div>'),
        k.pn(6, "w12", "a6", "fruitfly_E07", f'<div class="zpr" style="grid-template-columns:repeat(2,minmax(0,1fr));align-items:center;max-width:760px">{k_slip(k, "GPT 시아 ↔ 로컬 시아", "→ 두 화가의 차이")}{k_slip(k, "로컬 하루 ↔ 시아 ↔ 모아 ↔ 작화선생", "→ 인물에 따른 차이")}</div>'))
    O, B = "#c2410c", "#2b6cb0"
    m4 = k.board(
        k.pn(1, "w5 hero", "c1", "doctor_E08", '<div class="zpr"><div class="zbig">4가지</div></div>'),
        k.pn(2, "w7 f", "c2", "haru_E09", k_slip(k, "GPT: 샘플 그림 + 지시문", "로컬: 샘플을 보고 쓴 글")),
        k.pn(3, "", "c3", "sia_E10", f'<div class="zpr zq2">{k.fig("assets/refdiff/sia_gpt.webp", "GPT", "g")}{k.fig("assets/refdiff/sia_local.webp", "로컬", "l")}</div>'),
        k.pn(4, "", "c4", "teacher_E08", f'<div class="zpr"><span class="zsub">전신으로 읽은 비율(%)</span>{k.bars([("GPT", 117/310*100, O), ("로컬", 1166/1213*100, B)], 0, 100)}</div>'),
        k.pn(5, "", "c5", "moa_E08", f'<div class="zpr"><div class="zbig">{N["diff"]}</div><span class="zsub">{N["scenes"]}장면 가운데</span></div>'))
    s = K.wrap(s, r'(<section class="sec w" id="flow"><h2>.*?</h2>)(.*?)(</section>)', m1, k.fold("m1"))
    s = K.wrap(s, r'(<section class="sec w" id="care"><h2>.*?</h2>)(.*?)(</section>)', m4, k.fold("m4"))
    s = s.replace('<div class="fl">', K.mg(f'<div class="w">{k.guide("moa_E08", "g0", ("g1", "g2", "g3"))}</div>') + '<div class="fl">', 1)
    s = s.replace("</h1>", "</h1>" + K.mg(K.CSS + CSS + k.steps(["s1", "s2", "s3", "s4", "s5"])), 1)
    open(p, "w", encoding="utf-8").write(s); print("만화 대시보드: ko")

def k_slip(k, *a): return f'<div class="zpr">{k.slip(*a)}</div>'

if __name__ == "__main__": main()
