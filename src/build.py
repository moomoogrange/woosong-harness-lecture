"""우송대 AIEP 워크숍 특강·실습 발표 화면 만들기.
내용(화면 + 말할 원고)은 slides.py, 이 파일은 디자인과 조립만 맡는다.
디자인은 무무목장 웹사이트 타일 시스템(moomoo-landing-2026/design-system)을 따른다.
실행: python3 src/build.py  →  index.html (assets/, fonts/ 를 함께 씀)
발표: → ← 스페이스로 넘김, N 원고, F 전체화면, G 목차, P 인쇄(PDF)"""
import base64, html, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import slides as C  # noqa: E402

DS = os.path.expanduser("~/Projects/moomoogrange/moomoo-landing-2026/design-system")
FONTS = os.path.expanduser("~/Library/Fonts")
OUT = os.path.join(ROOT, "index.html")
e = html.escape

# ── 타일 스프라이트: 쓰는 타일만 남긴다 ──
sprite = open(os.path.join(DS, "tiles.svg")).read()
extra = ""
for n in range(101, 117):
    p = os.path.join(DS, "tiles", f"f-{n}.svg")
    if os.path.exists(p):
        inner = re.search(r"<svg[^>]*>(.*)</svg>", open(p).read(), re.S).group(1)
        extra += f'<symbol id="f-{n}" viewBox="0 0 96 96">{inner}</symbol>\n'
head_, _, _ = sprite.rpartition("</svg>")
sprite = head_ + extra + "</svg>"

S = C.SLIDES
body = "\n".join(
    f'<div class="slide" data-i="{i}" data-t="{e(s["toc"])}">{s["html"]}<div class="pg">{i + 1}</div></div>'
    for i, s in enumerate(S))
used = {int(x) for x in re.findall(r"#f-(\d+)", body)}
sprite = re.sub(r'<symbol id="f-(\d+)".*?</symbol>\n?',
                lambda m: m.group(0) if int(m.group(1)) in used else "", sprite, flags=re.S)

# ── 글꼴: 제목 고운돋움은 쓰는 글자만, 본문 Pretendard ──
os.makedirs(os.path.join(ROOT, "fonts"), exist_ok=True)
text = re.sub(r"<[^>]+>", "", body) + html.unescape(re.sub(r"<[^>]+>", "", body)) + C.TITLE + "0123456789①②③④⑤→·,.:%()?!"
tf = os.path.join(HERE, ".chars.txt")
open(tf, "w").write(text)
subprocess.run(["pyftsubset", os.path.join(HERE, "GowunDodum-Regular.ttf"), f"--text-file={tf}",
                "--flavor=woff2", f"--output-file={os.path.join(ROOT, 'fonts', 'gowun.woff2')}"], check=True)
os.remove(tf)
for w in ("Regular", "Bold"):
    subprocess.run(["pyftsubset", os.path.join(FONTS, f"Pretendard-{w}.otf"), "--unicodes=U+0020-007E,U+00B7,U+2013-2014,U+2018-201D,U+2022,U+2026,U+2192,U+2460-2464,U+3000-303F,U+AC00-D7A3,U+3131-318E,U+FF01-FF5E",
                    "--flavor=woff2", f"--output-file={os.path.join(ROOT, 'fonts', f'pretendard-{w.lower()}.woff2')}"], check=True)

CSS = open(os.path.join(HERE, "deck.css")).read()
JS = open(os.path.join(HERE, "deck.js")).read()
notes = [s["note"] + "\n\n" + s["ko"] for s in S]

doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(C.TITLE)} · {e(C.SPEAKER)}</title>
<style>{CSS}</style></head><body>{sprite}<div id="deck">{body}</div><div id="notes"></div><div id="toc"></div>
<div id="hint">→ next · ← back · N notes · G contents · F fullscreen · P print</div>
<script>const NOTES={repr(notes).replace("</", "<\\/")};
{JS}</script></body></html>"""
open(OUT, "w").write(doc)
print(OUT, f"{len(S)} slides, {len(doc) / 1e3:.0f}KB")
