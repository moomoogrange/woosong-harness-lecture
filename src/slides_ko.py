"""화면과 말할 원고. 한 장 = dict(toc=목차 이름, html=화면, note=원고).
숫자 기준일: 에이전트·스킬·메모 개수는 2026-12-08 JP 맥북에서 센 값, 도면·물탱크·바룩팀 일은 2026-11-28 강의계획서 값."""

TITLE = "수고인류의 리더십 — AI 에이전트팀과 일하는 법"
SPEAKER = "박요셉 · 무무목장"
EVENT = "우송대학교 AIEP Global Leaders Nexus Workshop 2026 · 2026. 12. 20.(일) · 동해청소년센터"

SKY_RUN = [36, 35, 11, 31, 36, 7, 35, 11]
LAND_RUN = [12, 69, 2, 68, 41, 12, 19, 2, 70]
FARM_RUN = [1, 2, 16, 65, 66, 67, 2, 101, 102]
FIELD_RUN = [44, 45, 46, 12, 52, 54, 55, 12, 43]
MAKE_GRID = [22, 81, 79, 23, 80, 18, 17, 73, 83, 27, 24, 72, 71, 91, 76, 82]
SKY_GRID = [3, 6, 4, 25, 21, 8, 40, 6, 3, 21, 25, 4]
LAND_GRID = [20, 64, 63, 110, 109, 57, 20, 63, 64, 57, 110, 109]

PH = "assets/photo/"
FC = "assets/faces/"


def t(n):
    return f'<svg><use href="#f-{n:02d}"/></svg>'


def frieze(run, cls="land bottom"):
    cells = "".join(t(n) for n in run) * 4
    return f'<div class="frieze {cls}"><div class="frieze-run">{cells}{cells}</div></div>'


def grid(tiles, cols, rows):
    seq = [tiles[i % len(tiles)] for i in range(cols * rows)]
    return f'<div class="tgrid" style="grid-template-columns:repeat({cols},1fr)">{"".join(t(n) for n in seq)}</div>'


def icon(n):
    return f'<span class="ticon">{t(n)}</span>'


def head(kicker, title):
    return f'<div class="kicker">{kicker}</div><h2>{title}</h2>'


def face(name, cls="face"):
    return f'<img class="{cls}" src="{FC}{name}.jpg" alt="">'


def divider(n, title, sub, tiles, fam):
    return f'''<section class="divider"><div class="dv-grid {fam}">{grid(tiles, 4, 5)}</div>
 <div class="dv-text"><div class="big-num">{n}</div><h2>{title}</h2><p>{sub}</p></div></section>'''


SLIDES = []


def add(toc, html, note):
    SLIDES.append(dict(toc=toc, html=html, note=note))


# ═════════════ 특강 (23분) ═════════════

add("표지", f'''<section class="cover" style="background-image:linear-gradient(180deg,rgba(20,44,32,0) 25%,rgba(20,44,32,.92) 80%),url({PH}air.jpg)">
 <div class="cover-text"><div class="kicker light">특강 · 실습 워크숍</div>
 <h1>수고인류의 리더십</h1><p class="sub">AI 에이전트팀과 일하는 법 — 해발 1,000m 목장의 하네스</p>
 <p class="by"><b>{SPEAKER}</b><span>{EVENT}</span></p></div></section>
 <div class="cover-band">{frieze(SKY_RUN, "sky")}</div>''',
    "안녕하세요. 강원 태백 해발 1,000미터에서 저지 젖소를 키우는 무무목장 박요셉입니다. 오늘 23분 동안 이야기하고, 이어서 여러분이 팀을 짜서 직접 에이전트를 만들어 봅니다.")

add("여는 질문", f'''<section class="ink center"><div class="ask-hand">✋</div>
 <h2 class="light">오늘 아침부터 지금까지<br>AI가 대신해 줄 수 있었던 일은<br>몇 개였나요?</h2>
 <p class="lead light">그중 절대 맡기고 싶지 않은 일은 무엇인가요?</p>{frieze(LAND_RUN)}</section>''',
    "손들어 볼까요. 하나 이상이라고 생각하는 분? 다섯 개 이상? … 그럼 그중에 절대 맡기고 싶지 않은 일이 있는 분? 그 일을 기억해 두세요. 마지막에 다시 물어보겠습니다.")

add("오늘 순서", f'''<section class="paper">{head("오늘 이야기", "네 가지를 이야기하고, 직접 만들어 봅니다")}
 <div class="cols3" style="gap:26px">
  <div class="card">{icon(6)}<div class="num">01</div><h3>같은 AI,<br>다른 결과</h3><p>결과를 가르는 것은 AI 바깥에 있습니다</p></div>
  <div class="card">{icon(73)}<div class="num">02</div><h3>하네스<br>다섯 칸</h3><p>지침, 절차, 확인, 나누기, 멈추는 곳</p></div>
  <div class="card">{icon(22)}<div class="num">03</div><h3>목장에서<br>해 본 일</h3><p>에이전트 70여 개와 일한 실제 사례</p></div>
  <div class="card">{icon(99)}<div class="num">04</div><h3>리더가<br>하는 일</h3><p>나누고, 묻고, 이름을 겁니다</p></div>
 </div>{frieze(FARM_RUN)}</section>''',
    "순서는 이렇습니다. 같은 AI인데 왜 결과가 다른지, 그 차이를 만드는 다섯 가지, 우리 목장에서 실제로 해 본 일, 그리고 리더가 할 일. 그다음이 실습입니다.")

add("발표자와 목장", f'''<section class="split"><div class="sp-photo" style="background-image:url({PH}cow.jpg)"></div>
 <div class="sp-text">{head("발표자", "저지 젖소를 키우고<br>우유와 치즈를 만듭니다")}
 <div class="facts">
  <div><b>1,000<small>m</small></b><span>강원 태백 매봉산, 해발 약 1,000m 초지</span></div>
  <div><b>2027</b><span>이때부터 사실상 혼자 목장을 꾸려야 합니다</span></div>
  <div><b>70<small>여 개</small></b><span>함께 일하는 AI 에이전트 (2026년 12월)</span></div>
 </div>{frieze(LAND_RUN)}</div></section>''',
    "저는 목동, 호텔 매니저, 수의과대학, 미디어 교육, 사회적 기업, 인테리어를 거쳐 2023년부터 이 목장을 맡았습니다. 2027년부터는 사실상 혼자 목장을 꾸려야 합니다. 소도 보고, 우유도 만들고, 장부도 쓰고, 관청 서류도 내야 합니다. 그래서 올해 AI 에이전트와 함께 일하는 방법을 만들기 시작했고, 지금은 70개 남짓 됩니다.")

# ── 1. 같은 AI, 다른 결과 ──
add("1장 · 같은 AI, 다른 결과", divider("01", "같은 AI라도<br>결과가 다릅니다", "무엇이 차이를 만드는가", SKY_GRID, "sky"),
    "첫 번째 이야기입니다.")

add("묻기와 맡기기", f'''<section class="paper">{head("묻기와 맡기기", "챗봇에 묻는 일과 일을 맡기는 일은 다릅니다")}
 <div class="vs">
  <div><div class="lab">묻기</div><h3>"우유 가격 어떻게 정해?"</h3><p>그럴듯한 일반론이 돌아옵니다.<br>틀려도 별일 없습니다.<br>읽고 끝납니다.</p></div>
  <div class="good"><div class="lab">맡기기</div><h3>"이번 달 우유 가격표를 고쳐 줘"</h3><p>우리 목장 원가, 지난 결정, 표기 규칙을 알아야 합니다.<br>틀리면 고객에게 그대로 나갑니다.<br>누가 확인할지 정해야 합니다.</p></div>
 </div>
 <div class="result">맡기려면 AI가 알아야 할 것, 지켜야 할 것, 확인할 방법을 따로 갖춰야 합니다</div>{frieze(FARM_RUN)}</section>''',
    "AI에게 묻는 것과 일을 맡기는 것은 다릅니다. 물으면 그럴듯한 답이 오고 읽고 끝납니다. 맡기면 그 결과가 고객에게, 관청에, 장부에 그대로 들어갑니다. 그러려면 AI가 우리 사정을 알아야 하고, 지켜야 할 규칙이 있어야 하고, 누군가 확인해야 합니다.")

add("새 대화는 빈 상태", f'''<section class="paper">{head("처음 겪은 일", "새 대화를 열 때마다<br>같은 설명을 다시 했습니다")}
 <div class="vs">
  <div class="bad"><div class="lab">월요일</div><h3>"우리 소는 저지종이고…"</h3><p>목장 사정, 제품 이름, 말투를 설명하고 일을 맡깁니다. 결과가 좋습니다.</p></div>
  <div class="bad"><div class="lab">화요일</div><h3>"우리 소는 저지종이고…"</h3><p>새 대화는 어제 일을 모릅니다. 같은 설명을 또 하고, 빠뜨린 것은 틀립니다.</p></div>
 </div>
 <div class="result warn">AI는 대화가 끝나면 우리 사정을 기억하지 못합니다. 알려 줄 것은 파일로 남겨야 합니다</div>{frieze(FARM_RUN)}</section>''',
    "처음에 가장 많이 한 일이 같은 설명을 반복하는 일이었습니다. 월요일에 목장 사정을 다 설명하면 결과가 좋습니다. 화요일에 새 대화를 열면 처음부터 다시 해야 합니다. 빠뜨린 부분은 틀립니다. 그래서 알려 줄 것을 파일로 남기기 시작했습니다.")

add("하네스란", f'''<section class="ink center">
 <div class="kicker light">이름 붙이기</div>
 <div class="quote">AI 모델을 뺀 나머지 전부,<br>AI가 일하는 환경을 <b class="hl" style="color:var(--b3)">하네스</b>라고 부릅니다</div>
 <div class="chips" style="justify-content:center;margin-top:60px"><span>지침 파일</span><span>절차 파일</span><span>참고 자료</span><span>확인 방법</span><span>역할 나누기</span><span>사람이 멈추는 곳</span></div>
 {frieze(SKY_RUN, "sky bottom")}</section>''',
    "AI 모델 자체는 우리가 바꿀 수 없습니다. 바꿀 수 있는 것은 그 바깥, AI가 일하는 환경입니다. 지침 파일, 참고 자료, 확인 방법, 누가 무엇을 맡는지, 어디서 사람에게 넘기는지. 2026년 들어 AI 회사들과 개발자들이 이것을 하네스라고 부르기 시작했습니다. 원래 말에게 채우는 마구라는 뜻입니다.")

add("하네스 엔지니어링", f'''<section class="paper">{head("하네스 엔지니어링", "실패를 보고, 모델 대신<br>하네스를 고칩니다")}
 <div class="chain">
  <div class="who"><div class="ppl">①</div><b>맡긴다</b><span>지금 하네스로 일을 맡깁니다</span></div><i>→</i>
  <div class="who"><div class="ppl">②</div><b>틀린다</b><span>어디서 왜 틀렸는지 봅니다</span></div><i>→</i>
  <div class="who"><div class="ppl">③</div><b>고친다</b><span>지침 한 줄, 확인 한 단계, 역할 하나를 더합니다</span></div><i>→</i>
  <div class="who person"><div class="ppl">④</div><b>다시 맡긴다</b><span>같은 실수가 다시 나오지 않는지 봅니다</span></div>
 </div>
 <div class="result">AI가 틀렸다고 화내는 대신, 다음에 안 틀리게 만드는 일입니다</div>{frieze(FARM_RUN)}</section>''',
    "하네스 엔지니어링은 거창한 게 아닙니다. 맡기고, 틀린 곳을 보고, 하네스를 한 줄 고치고, 다시 맡깁니다. AI에게 화내는 대신 다음에 같은 실수가 안 나오게 만드는 일입니다. 우리 목장에서 지난 몇 달 동안 한 일이 거의 다 이것입니다.")

# ── 2. 하네스 다섯 칸 ──
add("2장 · 하네스 다섯 칸", divider("02", "하네스<br>다섯 칸", "목장에서 실제로 쓰는 것으로 보여 드립니다", MAKE_GRID, "make"),
    "두 번째, 하네스를 다섯 칸으로 나눠 보겠습니다.")

add("다섯 칸 한눈에", f'''<section class="paper">{head("한눈에", "하네스는 다섯 칸으로 나눠 볼 수 있습니다")}
 <div class="five">
  <div><div class="n">①</div><h3>지침</h3><p>매번 하는 설명을 파일 한 장에</p><div class="ex">목장 규칙, 금지어, 호칭</div></div>
  <div><div class="n">②</div><h3>절차</h3><p>매번 하는 순서를 파일 한 장에</p><div class="ex">라벨 만들기, 서류 대조</div></div>
  <div><div class="n">③</div><h3>확인</h3><p>끝났다고 하기 전에 맞는지 보는 방법</p><div class="ex">원문 대조, 합계 다시 내기</div></div>
  <div><div class="n">④</div><h3>나누기</h3><p>만드는 쪽과 검사하는 쪽을 따로</p><div class="ex">작성 · 대조 · 반대편 검토</div></div>
  <div class="gate"><div class="n">⑤</div><h3>멈추는 곳</h3><p>사람 승인 없이는 넘어가지 않는 곳</p><div class="ex">돈, 법, 바깥으로 나가는 말</div></div>
 </div>{frieze(FARM_RUN)}</section>''',
    "지침, 절차, 확인, 나누기, 멈추는 곳. 이 다섯 가지입니다. 하나씩 목장에서 실제로 쓰는 파일로 보여 드리겠습니다. 오후 실습에서도 이 다섯 칸을 채웁니다.")

add("① 지침 파일", f'''<section class="paper"><div class="twocol"><div>{head("① 지침", "매번 하는 설명은<br>파일 한 장에")}
 <p class="lead">Claude Code는 일을 시작할 때마다 <b>CLAUDE.md</b>라는 파일을 먼저 읽습니다. 여기에 적은 것은 새 대화에서도 지킵니다.</p>
 <p class="lead">폴더를 읽어서 알 수 있는 것은 적지 않습니다. <b>읽어도 알 수 없는 우리만의 규칙</b>을 적습니다.</p></div>
 <div><div class="file"><div class="fname">~/.claude/CLAUDE.md (목장 전역 규칙, 일부)</div><pre><i>## 파일 자리 (사서 스마야)</i>
- 문서의 정본은 iCloud 번호 폴더 한 곳에 둔다.
  코드는 ~/Projects/&lt;레포&gt;에 둔다.
- 새 폴더를 만들기 전에는 반드시
  사서 에이전트 스마야를 불러
  <i>자리와 이름을 허락받는다.</i>
- 허락 없이 먼저 만들지 않는다.</pre></div></div></div>{frieze(FARM_RUN)}</section>''',
    "첫 번째 칸, 지침입니다. Claude Code라는 도구는 일을 시작할 때 CLAUDE.md라는 파일을 먼저 읽습니다. 우리 목장 컴퓨터의 전역 규칙 일부를 그대로 가져왔습니다. 파일이 여기저기 흩어지는 일이 계속 생겨서, 새 폴더를 만들기 전에는 사서 역할의 에이전트에게 자리를 허락받으라고 적었습니다. 사실 오늘 이 발표자료 폴더도 그렇게 만들었습니다.")

add("지적이 규칙이 된다", f'''<section class="paper"><div class="twocol"><div>{head("① 지침", "한 번 지적한 것은<br>규칙 한 줄이 됩니다")}
 <p class="lead">"출력 가능하게 세팅해 놔"를 출력해도 된다는 뜻으로 읽고, 라벨지도 없는 프린터로 견본을 보냈습니다.</p>
 <p class="lead">"나한테 승인도 안 받고 출력하면 어떻게 해." 그날 메모 파일이 하나 생겼고, 같은 일은 다시 없었습니다.</p>
 <div class="stats" style="margin-top:30px"><div class="stat"><b>198</b><span>이렇게 쌓인 메모 파일<br>(2026-12-08)</span></div></div></div>
 <div><div class="file"><div class="fname">memory/feedback_no_print_without_approval.md</div><pre><i>프린터로 아무것도 보내지 않는다.</i>
시험 1장, 견본도 JP가 "출력해"라고
한 뒤에만.

<u>Why:</u> 2026-11-08 설정 요청을 출력
허락으로 보고 견본 라벨을 보냈다.
라벨지가 없었다.

<u>How to apply:</u> 출력 직전까지만 하고,
파일·장수·프린터 상태를 말한 뒤
승인받는다.</pre></div></div></div>{frieze(FARM_RUN)}</section>''',
    "지침은 처음부터 완벽하게 쓰는 게 아닙니다. 틀릴 때마다 한 줄씩 늘어납니다. 11월에 제가 '이 컴퓨터에서 출력되게 설정해 놔'라고 했더니, AI가 그걸 출력해도 된다는 뜻으로 읽고 라벨지도 없는 프린터로 견본을 보냈습니다. 그날 메모 파일이 하나 생겼습니다. 무엇을 하지 말지, 왜 그런지, 어떻게 할지까지 적혀 있습니다. 그 뒤로 같은 일은 없었습니다. 이렇게 쌓인 메모가 지금 198개입니다.")

add("② 절차 파일", f'''<section class="paper"><div class="twocol"><div>{head("② 절차", "매번 하는 순서는<br>스킬 파일에")}
 <p class="lead">설명은 지침에, <b>순서</b>는 스킬(SKILL.md)에 적습니다. 평소에는 이름과 설명만 읽고, 그 일이 왔을 때 전체를 펼쳐 봅니다.</p>
 <div class="stats" style="margin-top:36px"><div class="stat"><b>99</b><span>목장 컴퓨터의 스킬<br>(2026-12-08)</span></div></div></div>
 <div><div class="file"><div class="fname">skills/moomoo-labels/SKILL.md (일부)</div><pre><i>무무목장 제품 라벨·스티커 제작</i>
앞면 원형 스티커(60mm), 뒷면 표시사항
라벨(100×80mm)을 데이터에서
HTML → PDF → 인쇄소용 .ai 로 만든다.

디자인 결정은 JP와 여러 번 갈아엎은
끝에 정해진 것이라
<i>다시 묻거나 되돌리지 않는다.</i></pre></div></div></div>{frieze(FARM_RUN)}</section>''',
    "두 번째 칸은 절차입니다. 라벨 만들기처럼 매번 같은 순서로 하는 일은 스킬이라는 파일에 적습니다. 이 라벨 스킬에는 '여러 번 갈아엎고 정한 디자인이니 다시 묻지 마라'는 줄도 들어 있습니다. 같은 질문을 다시 받지 않으려고 적은 줄입니다. 지금 99개가 있습니다.")

add("③ 확인", f'''<section class="paper">{head("③ 확인", "「다 했습니다」를<br>그대로 믿지 않습니다")}
 <div class="vs">
  <div class="bad"><div class="lab">확인 방법이 없으면</div><h3>사람이 확인 담당이 됩니다</h3><p>AI가 "끝났습니다"라고 하면 사람이 하나하나 열어 봐야 합니다. 바쁘면 그냥 넘어가고, 틀린 것이 밖으로 나갑니다.</p></div>
  <div class="good"><div class="lab">확인 방법을 주면</div><h3>스스로 고치고 다시 봅니다</h3><p>"합계를 원본에서 다시 내서 맞춰 봐", "인용한 조문을 원문과 한 글자씩 대조해 봐". 틀리면 고치고 다시 확인합니다.</p></div>
 </div>
 <div class="result">끝났다고 하기 전에, 확인한 결과를 보여 달라고 합니다</div>{frieze(FARM_RUN)}</section>''',
    "세 번째 칸, 확인입니다. AI는 아주 자신 있게 '다 했습니다'라고 합니다. 확인할 방법이 없으면 결국 사람이 다 열어 봐야 하고, 바쁘면 그냥 넘어갑니다. 그래서 확인 방법을 같이 줍니다. 합계를 원본에서 다시 내 보라, 인용한 법 조문을 원문과 대조해 보라. 그러면 스스로 틀린 것을 찾아 고칩니다.")

add("④ 나누기", f'''<section class="paper">{head("④ 나누기", "만든 에이전트는<br>자기 것을 검사하지 않습니다")}
 <div class="chain">
  <div class="who">{face("baruch")}<b>바룩</b><em>작성</em><span>관청에 낼 신청서·신고서 초안을 씁니다</span></div><i>→</i>
  <div class="who">{face("shaphan")}<b>사반</b><em>대조</em><span>법령 원문, 받은 서류와 한 글자씩 맞춰 봅니다</span></div><i>→</i>
  <div class="who">{face("nathan")}<b>나단</b><em>반대편</em><span>접수 담당 공무원 자리에서 읽고 반려될 곳을 찾습니다</span></div><i>→</i>
  <div class="who person"><div class="ppl">🧑‍🌾</div><b>사람</b><em>제출</em><span>제출은 언제나 사람이 합니다</span></div>
 </div>
 <p class="fine">검사자는 고쳐 쓰지 않고 판정만 냅니다. 고쳐 쓰는 순간 자기 것이 되어 다시 못 보기 때문입니다.</p>{frieze(FARM_RUN)}</section>''',
    "네 번째 칸, 나누기입니다. AI에게 자기 결과를 평가하라고 하면 칭찬부터 합니다. 그래서 만드는 에이전트와 검사하는 에이전트를 따로 둡니다. 관청 서류는 바룩이 쓰고, 사반이 원문과 한 글자씩 대조하고, 나단이 접수하는 공무원 입장에서 읽습니다. 검사자는 고쳐 쓰지 않고 판정만 합니다. 그리고 제출은 제가 합니다.")

add("11월 23일", f'''<section class="ink center">
 <div class="kicker light">2026년 11월 23일</div>
 <div class="quote">바룩이 쓴 영업신고 변경신고서를<br>두 검사자가 막았습니다</div>
 <div class="chips" style="justify-content:center;margin-top:56px"><span style="background:var(--red5)">그 신고는 5일 전에 이미 수리되어 있었다</span><span style="background:var(--red5)">면적 숫자가 서류끼리 달랐다</span></div>
 <p class="lead light" style="margin-top:50px">혼자 썼다면 그대로 냈을 서류입니다</p>{frieze(SKY_RUN, "sky bottom")}</section>''',
    "실제로 있었던 일입니다. 11월 23일에 바룩이 영업신고 변경신고서를 썼는데 검사자 둘이 막았습니다. 확인해 보니 그 신고는 5일 전에 이미 수리되어 있었고, 면적 숫자도 서류끼리 달랐습니다. 검사하는 칸이 없었다면 저는 그 서류를 그대로 냈을 겁니다.")

add("역할은 파일 한 장", f'''<section class="paper"><div class="twocol"><div>{head("④ 나누기", "에이전트 하나 =<br>파일 한 장")}
 <p class="lead">이름, 맡은 일 한 문장, 일하는 순서, 하지 않을 일. 이 파일 한 장이 에이전트 하나입니다.</p>
 <p class="lead">목장 에이전트는 성경 인물 이름을 씁니다. 이름이 겹치지 않고, 역할을 떠올리기 쉽습니다.</p></div>
 <div><div class="file"><div class="fname">agents/shimei.md (일부)</div><pre><u>name:</u> shimei
<u>description:</u> 시므이 — 오류 교차검증.
  서명·제출·게시 전 서류를 원본과
  한 글자씩 대조해 날짜·숫자·이름·
  법령 인용·문서 간 모순을 찾는다.
  <i>만든 에이전트가 아닌 검사자로만 쓴다.</i>
  <i>고쳐 쓰지 않고 판정만 낸다.</i>

2026-10-22 JP 지시로 만들었다. 그날
서명 서류에서 날짜 오류가 나왔다.</pre></div></div></div>{frieze(FARM_RUN)}</section>''',
    "에이전트 하나는 결국 파일 한 장입니다. 이름, 무엇을 하는지, 어떤 순서로 하는지, 무엇을 하지 않는지. 시므이라는 검사 에이전트는 10월 22일 서명할 서류에서 날짜 오류가 나온 날 만들었습니다. 실패 하나가 에이전트 하나가 된 경우입니다.")

add("⑤ 멈추는 곳", f'''<section class="paper">{head("⑤ 멈추는 곳", "이 네 곳에서는<br>반드시 사람에게서 멈춥니다")}
 <div class="gates">
  <div><div><b>돈 내보내기</b><span>결제, 발주, 송금은 사람이 승인한 뒤에만</span></div></div>
  <div><div><b>법 해석</b><span>AI는 근거를 찾고, 결론은 사람이 내립니다</span></div></div>
  <div><div><b>바깥으로 나가는 말</b><span>고객 답변, 게시물, 메일, 관청 제출</span></div></div>
  <div><div><b>되돌릴 수 없는 일</b><span>삭제, 서명, 인쇄, 계약</span></div></div>
 </div>
 <p class="fine">목장에서는 이 네 곳을 '하드게이트'라고 부릅니다. 인쇄도 화면으로 전 쪽을 확인하고 승인한 뒤에만 합니다.</p>{frieze(FARM_RUN)}</section>''',
    "다섯 번째 칸은 멈추는 곳입니다. 돈이 나가는 일, 법을 해석하는 일, 바깥으로 나가는 말, 되돌릴 수 없는 일. 이 네 곳에서는 AI가 아무리 잘해도 사람이 승인해야 넘어갑니다. 저희는 이걸 하드게이트라고 부릅니다. 인쇄 한 장도 제가 화면으로 보고 승인해야 나갑니다.")

# ── 3. 목장 사례 ──
add("3장 · 목장에서 해 본 일", divider("03", "목장에서<br>해 본 일", "마스터플랜 · 물탱크 · 그리고 실패", LAND_GRID, "land"),
    "세 번째, 이 다섯 칸으로 목장에서 실제로 무엇을 했는지 보여 드리겠습니다.")

add("마스터플랜 팀", f'''<section class="paper">{head("마스터플랜", "새 착유동과 유가공체험시설을 팀으로 설계했습니다")}
 <div class="plan">
  <div><div class="st">계획</div><div class="fs">{face("joshua", "")}{face("lydia", "")}{face("sheshbazzar", "")}</div><div><div class="ds">무엇을 왜 짓는지, 예산 범위, 판매 숫자, 받을 수 있는 지원사업</div><div class="nm">여호수아 · 루디아 · 세스바살</div></div></div>
  <div><div class="st">땅 · 건축</div><div class="fs">{face("uzziah", "")}{face("shallun", "")}{face("noah", "")}</div><div><div class="ds">물길과 소가 다니는 길, 건물 자리를 먼저 정하고 높이를 서로 맞춤</div><div class="nm">웃시야 · 살룬 · 노아</div></div></div>
  <div><div class="st">전기 · 제어</div><div class="fs">{face("zechariah", "")}{face("ahimaaz", "")}{face("ezekiel", "")}</div><div><div class="ds">건물 자리와 크기가 정해진 뒤 전기·통신·자동제어 설계</div><div class="nm">스가랴 · 아히마아스 · 에스겔</div></div></div>
  <div><div class="st">검사 · 견적</div><div class="fs">{face("jahath", "")}{face("amos", "")}{face("jehoiada", "")}{face("micaiah", "")}</div><div><div class="ds">계산을 처음부터 다시 해 봄. 견적이 넘치면 계획으로 되돌림. 미가야는 반대편에서 물음</div><div class="nm">야핫 · 아모스 · 여호야다 · 미가야</div></div></div>
  <div class="me"><div class="st">결정</div><div class="fs"><span class="ppl">🧑‍🌾</span></div><div class="ds">안이 갈리면 두 안을 비용과 함께 올립니다. 고르는 것은 사람입니다</div></div>
 </div>{frieze(FARM_RUN)}</section>''',
    "목장에 새 착유동과 유가공체험시설을 짓는 계획입니다. 여호수아가 무엇을 왜 지을지 정리하면, 땅과 건축 팀이 자리를 잡고, 전기와 제어 팀이 설계하고, 검사 팀이 처음부터 다시 계산합니다. 견적이 예산을 넘으면 계획으로 되돌아갑니다. 팀끼리 안이 갈리면 두 안을 비용과 함께 저에게 올립니다. 고르는 건 저입니다.")

add("나온 것", f'''<section class="paper">{head("2026년 11월 말까지", "나온 것과 사람이 한 것")}
 <div class="stats">
  <div class="stat"><b>714<small>장</small></b><span>도면 16묶음<br>목장 시설 사이트에 올림</span></div>
  <div class="stat"><b>11<small>번</small></b><span>전체 배치를 고친 횟수</span></div>
  <div class="stat"><b>30<small>톤</small></b><span>물탱크 기초를 2026년 10월<br>목장이 직접 시공</span></div>
 </div>
 <div class="result">물탱크: 기초 설계도, 배근도, 시공도면 10장, 견적 요청서, 57쪽 현장 매뉴얼은 에이전트와 함께.<br>철근을 묶고 콘크리트를 부은 것은 사람입니다.</div>
 <p class="fine">facility.moomooranch.net · 숫자는 2026-11-28 강의계획서 기준</p>{frieze(FARM_RUN)}</section>''',
    "11월 말까지 도면이 16묶음 714장 나왔고, 전체 배치는 열한 번 고쳤습니다. 계획만 세운 건 아닙니다. 10월에 30톤 물탱크 기초를 목장이 직접 지었습니다. 도면, 견적 요청서, 57쪽짜리 현장 매뉴얼은 에이전트와 같이 만들었지만, 철근을 묶고 콘크리트를 부은 건 사람입니다. 현장에서 터파기를 안 하기로 바꾸자 높이와 도면을 다시 맞춰야 했습니다.")

add("3D 영상", f'''<section class="film"><video src="assets/film/dairy3d.mp4" poster="assets/film/dairy3d.jpg" muted playsinline loop preload="auto"></video>
 <div class="cap">유가공체험시설 공정 3D · 약 1분</div></section>''',
    "유가공체험시설의 공정 3D입니다. 원유를 받아서 살균하고, 병에 담고, 치즈와 버터를 만드는 순서대로 보여 줍니다. (1분 재생)")

add("실패", f'''<section class="paper">{head("솔직하게", "잘 안 된 것도 있습니다")}
 <div class="vs">
  <div class="bad"><div class="lab">2026년 11월 22일</div><h3>하루에 에이전트 25명쯤</h3><p>만들고 프로그램도 여럿 세웠습니다. 그런데 처음부터 끝까지 돌려 본 일은 하나도 없었습니다.</p></div>
  <div class="good"><div class="lab">그 뒤로 바꾼 것</div><h3>늘리기 전에 한 가지를 끝까지</h3><p>사람과 도구를 더 늘리기 전에, 끝까지 해낼 일 하나를 정하고 그것부터 돌립니다. 일이 겹친 에이전트 5개는 내보냈습니다.</p></div>
 </div>
 <div class="result">에이전트 수가 아니라, 끝까지 해낸 일로 평가합니다</div>{frieze(FARM_RUN)}</section>''',
    "잘 안 된 것도 말씀드려야 공평합니다. 11월 22일 하루에 에이전트를 25명쯤 만들었습니다. 그런데 처음부터 끝까지 돌려 본 일은 하나도 없었습니다. 그 뒤로는 늘리기 전에 한 가지 일을 끝까지 해냅니다. 일이 겹친 에이전트 다섯은 내보냈습니다. 몇 개를 만들었는지보다 무엇을 끝냈는지가 중요합니다.")

# ── 4. 리더가 하는 일 ──
add("4장 · 리더가 하는 일", divider("04", "리더가<br>하는 일", "수고인류의 리더십", SKY_GRID, "sky"),
    "마지막 네 번째 이야기입니다.")

add("딸깍과 한 땀", f'''<section class="paper">{head("『수고인류』 송길영", "결과가 쉬워질수록, 직접 들인 수고가 값이 됩니다")}
 <div class="cols3">
  <div class="card grn">{icon(91)}<h3 style="margin-top:20px">딸깍</h3><p>AI에게 맡길 일.<br>뜻 없는 반복, 정리, 초안, 대조.</p></div>
  <div class="card blu">{icon(99)}<h3 style="margin-top:20px">한 땀</h3><p>직접 할 일.<br>소를 보는 눈, 사람을 만나는 일, 쌓아 가는 숙련.</p></div>
  <div class="card red">{icon(6)}<h3 style="margin-top:20px">하드게이트</h3><p>사람이 승인할 일.<br>돈, 법, 바깥으로 나가는 말, 되돌릴 수 없는 일.</p></div>
 </div>
 <p class="fine">수고는 고생과 다릅니다. 스스로 해 볼 만하다고 고른 일에 시간을 쓰고 책임지는 것입니다.</p>{frieze(LAND_RUN)}</section>''',
    "송길영 작가의 『수고인류』는 버튼 한 번에 결과가 나오는 시대일수록 사람이 직접 들인 수고가 그 사람의 값이 된다고 말합니다. 저는 일을 세 가지로 나눕니다. AI에게 맡길 딸깍, 직접 할 한 땀, 사람이 승인해야 하는 하드게이트. 오늘 실습의 첫 워크시트도 이 세 칸입니다.")

add("리더 세 가지", f'''<section class="paper">{head("리더는", "세 가지를 합니다")}
 <div class="cols3">
  <div class="card">{icon(73)}<div class="num">01</div><h3>나눠 준다</h3><p>사람이든 AI든 누가 무엇을 맡고 어디서 멈출지 정합니다. 하네스를 짜는 일입니다.</p></div>
  <div class="card">{icon(98)}<div class="num">02</div><h3>묻는다</h3><p>"이건 틀렸어"라고 짚으려면 그 일을 깊이 알아야 합니다. 제가 에이전트 결과를 가려낼 수 있는 것은 그 일들을 직접 해 봤기 때문입니다.</p></div>
  <div class="card">{icon(99)}<div class="num">03</div><h3>이름을 건다</h3><p>일은 맡겨도 책임은 맡길 수 없습니다. 바깥으로 나가는 것에는 사람의 이름이 붙습니다.</p></div>
 </div>{frieze(LAND_RUN)}</section>''',
    "리더는 세 가지를 합니다. 나눠 줍니다. 누가 무엇을 맡고 어디서 멈출지. 묻습니다. 틀린 걸 틀렸다고 하려면 그 일을 알아야 합니다. 제가 도면이나 수의 판단을 가려낼 수 있는 건 목동, 수의대, 인테리어를 직접 해 봤기 때문입니다. 그리고 이름을 겁니다. 일은 맡겨도 책임은 못 맡깁니다.")

add("맺음말", f'''<section class="ink center">
 <div class="quote">AI가 할 수 있는 일은 AI에게 맡기세요.<br>아낀 시간은 AI가 못 하는 일에 쓰세요.<small>끝까지 버티는 힘, 사람을 돌보는 일, 이름을 거는 일</small></div>
 {frieze(LAND_RUN)}</section>''',
    "AI가 할 수 있는 일은 AI에게 맡기세요. 그렇게 아낀 시간은 AI가 못 하는 일에 쓰세요. 끝까지 버티는 힘, 사람을 돌보는 일, 이름을 거는 일입니다. 처음에 기억해 두라고 한 '절대 맡기고 싶지 않은 일', 그게 여러분의 한 땀입니다. 이제 직접 만들어 보겠습니다.")

# ═════════════ 실습 워크숍 ═════════════

add("실습 · 우리 팀의 하네스", divider("실습", "우리 팀의<br>하네스 만들기", "3인 1팀 · 팀원마다 에이전트 1개", MAKE_GRID, "make"),
    "지금부터 실습입니다. 3명이 한 팀입니다.")

add("미션과 시간표", f'''<section class="paper">{head("미션", "작은 프로젝트 하나를 에이전트 3개와 끝까지")}
 <div class="tt">
  <div><span class="t">0:00–0:10</span><b>팀과 역할 정하기</b><span class="o">팀 이름 · 오너 · 설계자 · 검증자</span></div>
  <div><span class="t">0:10–0:25</span><b>워크시트 1 · 수고 지도</b><span class="o">딸깍 / 한 땀 / 하드게이트</span></div>
  <div><span class="t">0:25–0:40</span><b>워크시트 2 · 하네스 카드</b><span class="o">에이전트마다 다섯 칸</span></div>
  <div><span class="t">0:40–1:20</span><b>워크시트 3 · 만들고, 돌리고, 검사하고, 고치기</b><span class="o">실행 기록 · 첫 결과물</span></div>
  <div><span class="t">1:20–1:55</span><b>발표 · 이름 걸기</b><span class="o">팀당 3분 + 질문 1분</span></div>
  <div><span class="t">1:55–2:05</span><b>성찰</b><span class="o">한 문장</span></div>
 </div>
 <p class="fine">시간이 짧으면 워크시트 3을 30분, 발표를 팀당 2분으로 줄입니다.</p>{frieze(FARM_RUN)}</section>''',
    "정말 해 보고 싶은 작은 프로젝트 하나를 고르고, 팀원마다 에이전트를 하나씩 만들어 같이 일하게 합니다. 시간표는 이렇습니다. 가장 긴 시간은 워크시트 3, 만들고 돌리고 검사하고 고치는 시간입니다.")

add("팀 안의 세 역할", f'''<section class="paper">{head("역할", "팀 안에서 세 가지를 나눠 맡습니다")}
 <div class="cols3">
  <div class="card red"><div class="num">오너</div><h3>왜 하는지 붙든다</h3><p>프로젝트의 이유를 끝까지 붙들고, 하드게이트에서 최종 승인합니다. 발표 때 이름을 겁니다.</p></div>
  <div class="card grn"><div class="num">설계자</div><h3>하네스를 짠다</h3><p>하네스 카드와 지시문을 다듬고, 에이전트끼리 일을 주고받는 순서를 짭니다.</p></div>
  <div class="card blu"><div class="num">검증자</div><h3>판정만 한다</h3><p>틀린 점, 지어낸 정보, 빠진 것을 찾습니다. 직접 고치지 않고 판정만 합니다.</p></div>
 </div>
 <p class="fine">대학생 리더가 팀장을 맡고, 청소년 팀원과 유학생의 의견이 결과물에 들어가게 합니다.</p>{frieze(FARM_RUN)}</section>''',
    "팀 안에서도 목장과 똑같이 나눕니다. 오너는 이유를 붙들고 최종 승인을 합니다. 설계자는 하네스를 짭니다. 검증자는 고치지 않고 판정만 합니다. 대학생 리더는 팀장으로서 청소년 팀원과 유학생 친구의 의견이 결과물에 꼭 들어가게 해 주세요.")

add("프로젝트 고르기", f'''<section class="paper">{head("프로젝트 고르기", "진짜 필요하고, 40분 안에 첫 결과가 나올 크기")}
 <div class="vs">
  <div><div class="lab">강원도의 문제</div><h3>오늘 해커톤 주제와 이어서</h3><p>· 관광객이 여름에만 몰리는 바닷가 마을의 겨울 프로그램<br>· 청소년이 떠나는 소도시의 주말 활동 안내<br>· 지역 특산물 가게의 SNS 홍보 1주 계획</p></div>
  <div><div class="lab">우리 동아리</div><h3>내일 바로 쓸 것</h3><p>· 2월 신입생 OT 체험 스테이션 기획안<br>· 신입부원 모집 홍보물과 면접 질문<br>· 유학생을 위한 생활 안내서(한·영)</p></div>
 </div>{frieze(FARM_RUN)}</section>''',
    "프로젝트는 진짜 필요한 것으로 고르세요. 오늘 해커톤 주제인 강원도 문제도 좋고, 2월 신입생 OT처럼 동아리에서 바로 쓸 것도 좋습니다. 크기는 40분 안에 첫 결과가 나올 정도로 작게 잡습니다.")

add("워크시트 1 · 수고 지도", f'''<section class="paper">{head("워크시트 1 · 15분", "수고 지도: 프로젝트의 일을 세 칸으로 나눕니다")}
 <div class="cols3">
  <div class="card grn"><h3>딸깍</h3><p>AI에게 맡길 일</p><p style="font-size:25px;color:var(--a3)">예: 비슷한 행사 사례 조사, 홍보문 초안 세 가지, 예산표 서식</p></div>
  <div class="card blu"><h3>한 땀</h3><p>우리가 직접 할 일</p><p style="font-size:25px;color:var(--a3)">예: 동아리 선배 인터뷰, 현장 사진, 무엇을 할지 고르기</p></div>
  <div class="card red"><h3>하드게이트</h3><p>사람 승인 없이는 안 되는 일</p><p style="font-size:25px;color:var(--a3)">예: 예산 확정, 바깥에 게시, 실명이 들어간 자료</p></div>
 </div>
 <p class="fine">딸깍 칸에서 에이전트 3개가 맡을 일을 고릅니다. 한 땀 칸은 비워 두지 않습니다.</p>{frieze(FARM_RUN)}</section>''',
    "첫 워크시트는 수고 지도입니다. 프로젝트에 필요한 일을 전부 적고 세 칸으로 나눕니다. 딸깍 칸에서 에이전트 셋이 맡을 일을 고르세요. 한 땀 칸이 비어 있으면 안 됩니다. 그건 여러분이 이 프로젝트에서 한 일이 없다는 뜻입니다.")

add("워크시트 2 · 하네스 카드", f'''<section class="paper">{head("워크시트 2 · 15분", "하네스 카드: 에이전트마다 다섯 칸을 채웁니다")}
 <table class="map">
  <tr><th>칸</th><th>적을 것</th><th>무무목장 여호수아의 예</th></tr>
  <tr><td>① 지침</td><td>이름과 맡은 일 한 문장, 말투, 출력 형식</td><td>"새 시설 계획을 세우고 팀들이 낸 숫자와 설계를 모아 계획을 고친다"</td></tr>
  <tr><td>② 절차</td><td>일하는 순서</td><td>"판매 숫자는 루디아에게, 건물 자리는 웃시야에게 먼저 받는다"</td></tr>
  <tr><td>③ 확인</td><td>끝내기 전에 스스로 볼 것, 자료</td><td>"숫자는 공유 장부의 값을 쓰고, 근거가 없으면 '확인 필요'라고 쓴다"</td></tr>
  <tr><td>④ 나누기</td><td>누구에게 받고 누구에게 넘기는지</td><td>"결과는 검사 팀(야핫·아모스)에게 넘긴다"</td></tr>
  <tr><td>⑤ 멈추는 곳</td><td>절대 하지 않을 일, 사람에게 넘길 지점</td><td>"안이 갈리면 직접 정하지 않고 두 안을 올린다. 지출은 사람 승인 뒤"</td></tr>
 </table>{frieze(FARM_RUN)}</section>''',
    "두 번째 워크시트는 하네스 카드입니다. 아까 본 다섯 칸을 에이전트마다 채웁니다. 오른쪽은 우리 목장 여호수아의 실제 카드를 줄인 것입니다. 특히 다섯 번째 칸, 하지 않을 일을 꼭 적으세요.")

add("도구에 넣기", f'''<section class="paper">{head("어디에 넣나", "쓰는 도구마다 이름만 다르고 자리는 같습니다")}
 <table class="map">
  <tr><th>하네스 칸</th><th>Claude Projects</th><th>ChatGPT GPTs</th><th>Gemini Gems</th></tr>
  <tr><td>①②③⑤ 지시문</td><td>프로젝트 지침</td><td>Instructions</td><td>지침</td></tr>
  <tr><td>참고 자료</td><td>프로젝트 파일</td><td>Knowledge</td><td>파일 추가</td></tr>
  <tr><td>④ 나누기</td><td colspan="3">에이전트마다 따로 만들고, 결과를 다음 에이전트에 붙여 넣습니다. 넘기는 것은 사람이 합니다</td></tr>
 </table>
 <p class="fine">도구마다 무료 플랜에서 되는 기능이 다릅니다. 팀에서 되는 도구 하나로 통일하세요. 셋 다 안 되면 새 대화 맨 앞에 지시문을 붙여 넣어도 됩니다.</p>{frieze(FARM_RUN)}</section>''',
    "하네스 카드를 어디에 넣는지입니다. Claude Projects는 프로젝트 지침, GPTs는 Instructions, Gems는 지침 칸에 지시문을 넣고, 참고 자료는 파일로 올립니다. 에이전트끼리 넘기는 일은 오늘은 여러분이 결과를 복사해서 다음 에이전트에 붙여 넣습니다. 도구가 안 되면 새 대화 맨 앞에 지시문을 붙여 넣는 것만으로도 하네스가 됩니다.")

add("지시문 틀", f'''<section class="paper"><div class="twocol"><div>{head("지시문 틀", "이대로 복사해서<br>빈칸을 채우세요")}
 <p class="lead">practice/README.md에 같은 틀이 있습니다. 한국어와 영어 중 편한 말로 쓰세요.</p></div>
 <div><div class="file"><div class="fname">에이전트 지시문</div><pre><i>너는 [이름]이다. [맡은 일 한 문장].</i>
<u>## 일하는 순서</u>
1. … 2. … 3. …
<u>## 지킬 것</u>
- 출력은 [표/목록/글 300자]로.
- 근거가 없으면 지어내지 말고
  "확인 필요"라고 쓴다.
<u>## 끝내기 전에 확인</u>
- [무엇을] 다시 보고 결과를 함께 보여 준다.
<u>## 하지 않을 일</u>
- [ ]는 하지 않고 사람에게 넘긴다.</pre></div></div></div>{frieze(FARM_RUN)}</section>''',
    "지시문 틀입니다. 실습 자료에 똑같이 들어 있으니 복사해서 빈칸만 채우면 됩니다. 꼭 들어가야 할 줄이 두 개 있습니다. 근거가 없으면 지어내지 말고 '확인 필요'라고 쓸 것, 그리고 하지 않을 일.")

add("검증자 에이전트", f'''<section class="paper"><div class="twocol"><div>{head("검증자", "검증자 에이전트는<br>판정만 합니다")}
 <p class="lead">검증자는 만든 에이전트와 <b>다른 대화</b>에서 만듭니다. 결과물만 붙여 넣고 판정을 받습니다.</p>
 <div class="chips"><span>통과</span><span>고침 (어디를 왜)</span><span style="border-color:var(--red);color:var(--red)">막음</span></div></div>
 <div><div class="file"><div class="fname">검증자 지시문</div><pre><i>너는 검사자다. 고쳐 쓰지 말고 판정만 낸다.</i>
받은 결과물을 문장마다 보고:
- 사실·숫자·이름이 근거와 맞는가
- 근거 없이 지어낸 내용이 있는가
- 지시문의 형식과 경계를 지켰는가
- 빠진 것이 있는가
출력: <i>통과 / 고침 / 막음</i>
그리고 걸린 곳마다 이유 한 줄.</pre></div></div></div>{frieze(FARM_RUN)}</section>''',
    "검증자 에이전트는 반드시 다른 대화에서 만드세요. 같은 대화에서 '검사해 봐'라고 하면 자기가 쓴 걸 칭찬합니다. 결과물만 붙여 넣고 통과, 고침, 막음 셋 중 하나로 판정을 받습니다.")

add("워크시트 3 · 돌리기", f'''<section class="paper">{head("워크시트 3 · 40분", "만들고, 돌리고, 검사하고, 고칩니다")}
 <div class="chain">
  <div class="who"><div class="ppl">1</div><b>맨손으로</b><span>지시문 없이 같은 일을 한 번 시켜 결과를 남깁니다</span></div><i>→</i>
  <div class="who"><div class="ppl">2</div><b>하네스로</b><span>하네스 카드를 넣은 에이전트로 다시 시킵니다</span></div><i>→</i>
  <div class="who"><div class="ppl">3</div><b>검사</b><span>검증자에게 판정을 받습니다</span></div><i>→</i>
  <div class="who person"><div class="ppl">4</div><b>한 줄 고치기</b><span>틀린 곳을 막는 줄을 지시문에 더하고 다시 돌립니다</span></div>
 </div>
 <div class="result">실행 기록에 남길 것: 맨손과 하네스의 차이 · AI가 틀린 순간 · 더한 한 줄</div>{frieze(FARM_RUN)}</section>''',
    "가장 긴 40분입니다. 먼저 지시문 없이 맨손으로 한 번 시켜 보세요. 그다음 하네스 카드를 넣은 에이전트로 다시 시킵니다. 검증자 판정을 받고, 틀린 곳이 있으면 그걸 막는 줄을 지시문에 한 줄 더하고 다시 돌립니다. 이게 오늘 처음에 말한 하네스 엔지니어링입니다.")

add("안전 수칙", f'''<section class="paper">{head("안전 수칙", "시작하기 전에 꼭 지킵니다")}
 <div class="gates">
  <div><div><b>개인정보 넣지 않기</b><span>주민번호, 비밀번호, 연락처, 학교·실명은 입력하지 않습니다</span></div></div>
  <div><div><b>청소년은 새로 가입하지 않기</b><span>도구마다 가입 나이가 다릅니다. 팀 대학생의 화면으로 함께 합니다</span></div></div>
  <div><div><b>바깥에 올리기 전 동의</b><span>청소년 팀원의 사진과 결과물은 동의 절차를 확인한 뒤 공유합니다</span></div></div>
  <div><div><b>AI 결과는 초안</b><span>숫자와 사실에는 '초안' 표시를 붙이고, 검증자 판정 전에는 쓰지 않습니다</span></div></div>
 </div>{frieze(FARM_RUN)}</section>''',
    "시작 전에 안전 수칙입니다. 개인정보는 넣지 않습니다. 청소년 팀원은 새로 가입하지 말고 대학생 화면으로 같이 합니다. 청소년 사진과 결과물은 동의를 확인한 뒤에만 공유합니다. 그리고 AI 결과는 검증 전까지 초안입니다.")

add("발표와 투표", f'''<section class="paper">{head("발표 · 팀당 3분", "다섯 가지를 말하고, 네 질문으로 서로 봅니다")}
 <div class="twocol" style="margin-top:40px">
  <div><ul style="margin-top:0"><li>프로젝트와 "왜"</li><li>에이전트 3개의 하네스</li><li>결과물</li><li>AI가 틀린 순간과 잡아낸 방법</li><li>이름 걸기 선언</li></ul></div>
  <div><div class="result" style="margin-top:0;font-weight:400;color:var(--a1)"><b>투표 네 질문</b><br>· "왜"가 분명한가<br>· 딸깍과 한 땀을 잘 나눴나<br>· AI의 실수를 스스로 잡아냈나<br>· 이름 걸기 선언이 구체적인가</div></div>
 </div>{frieze(FARM_RUN)}</section>''',
    "발표는 팀당 3분입니다. 프로젝트와 이유, 에이전트 셋의 하네스, 결과물, AI가 틀린 순간과 어떻게 잡았는지, 그리고 이름 걸기 선언. 점수 대신 이 네 질문으로 서로 보고 투표합니다. 가장 중요한 건 네 번째, AI의 실수를 스스로 잡아냈는지입니다.")

add("이름 걸기와 성찰", f'''<section class="ink center">
 <div class="kicker light">마무리 · 한 문장</div>
 <div class="quote">나는 무엇에<br>내 이름을 걸 것인가</div>
 <p class="lead light" style="margin-top:46px">앞으로도 AI에게 맡기지 않을 일 하나<br>1년 동안 한 땀 한 땀 쌓고 싶은 숙련 하나</p>
 {frieze(LAND_RUN)}</section>''',
    "마지막으로 한 문장씩 써 주세요. 나는 무엇에 내 이름을 걸 것인가. 그리고 앞으로도 AI에게 맡기지 않을 일 하나, 1년 동안 쌓고 싶은 숙련 하나.")

add("고맙습니다", f'''<section class="cover" style="background-image:linear-gradient(180deg,rgba(20,44,32,.15) 20%,rgba(20,44,32,.92) 75%),url({PH}fall.jpg)">
 <div class="cover-text"><h1>고맙습니다</h1><p class="sub">발표 화면·실습 자료: moomoogrange.github.io/woosong-harness-lecture</p>
 <p class="by"><b>{SPEAKER}</b><span>moomooranch.net · facility.moomooranch.net</span></p></div></section>
 <div class="cover-band">{frieze(LAND_RUN, "land")}</div>''',
    "고맙습니다. 실습 자료와 오늘 화면은 링크로 드립니다. 목장에 오시면 소도 보여 드리겠습니다.")
