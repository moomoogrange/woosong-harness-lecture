"""발표 스크립트(md·PDF)를 slides.py 원고에서 만든다. 실행: python3 src/script.py <저장할 폴더>"""
import html, os, subprocess, sys, tempfile
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slides as C  # noqa: E402

OUT = os.path.join(sys.argv[1], "2026-12-20_발표스크립트")
CSS = '''@page{size:A4;margin:16mm}body{font-family:Pretendard,"Apple SD Gothic Neo",sans-serif;color:#111}h1{font-size:19pt;margin:0 0 4pt}h2{font-size:15pt;border-bottom:2px solid #2C6349;color:#2C6349;margin:18pt 0 8pt}.s{break-inside:avoid;margin:0 0 15pt}.t{font-weight:700;font-size:11pt;color:#2C6349}.e{font-size:14.5pt;line-height:1.5;margin:3pt 0}.k{font-size:10.5pt;line-height:1.5;color:#555;margin:0}'''
T = "수고인류의 리더십: AI와 함께 성장하는 리더"
D = "2026-12-20(일) 동해청소년센터 · 특강 13:00–13:30 · 해커톤 13:30–16:30 · 발표 16:30–17:00"
e = html.escape
md = f"# {T} · 발표 스크립트\n\n{D}\n\n# 특강\n\n"
h = f'<!DOCTYPE html><html lang="ko"><meta charset="utf-8"><style>{CSS}</style><h1>{T}</h1><p class="k">{D}</p><h2>특강</h2>'
for i, s in enumerate(C.SLIDES, 1):
    if s["toc"] == "Workshop":
        md += "# 실습\n\n"
        h += "<h2>실습</h2>"
    md += f"## {i}. {s['toc']}\n\n{s['note']}\n\n> {s['ko']}\n\n"
    h += f"<div class=s><div class=t>{i}. {e(s['toc'])}</div><p class=e>{e(s['note'])}</p><p class=k>{e(s['ko'])}</p></div>"
open(OUT + ".md", "w").write(md.rstrip() + "\n")
with tempfile.TemporaryDirectory() as d:
    open(d + "/s.html", "w").write(h)
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless", "--disable-gpu",
                    f"--user-data-dir={d}/p", "--no-pdf-header-footer", f"--print-to-pdf={OUT}.pdf", f"file://{d}/s.html"],
                   check=True, stderr=subprocess.DEVNULL)
print(OUT, len(C.SLIDES))
