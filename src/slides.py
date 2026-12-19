"""Slides and speaker script. One slide = dict(toc, html, note, ko).
note = what Joseph says in English, ko = the same thing in Korean (for rehearsal).
2026-12-19: cut from 54 to 28 slides. Only things JP really uses.
Agent use: counted from Claude Code session logs on JP's MacBook, 2026-11-04 to 2026-12-19 (35 days with logs)."""

TITLE = "Leaders Who Grow with AI"
SPEAKER = "Joseph Park · MooMoo Ranch"
EVENT = "Woosong University AIEP Global Leaders Nexus Workshop 2026 · Sun, Dec 20, 2026 · Donghae Youth Center"

SKY_RUN = [36, 35, 11, 31, 36, 7, 35, 11]
LAND_RUN = [12, 69, 2, 68, 41, 12, 19, 2, 70]
FARM_RUN = [1, 2, 16, 65, 66, 67, 2, 101, 102]
FIELD_RUN = [44, 45, 46, 12, 52, 54, 55, 12, 43]
MAKE_GRID = [22, 81, 79, 23, 80, 18, 17, 73, 83, 27, 24, 72, 71, 91, 76, 82]
SKY_GRID = [3, 6, 4, 25, 21, 8, 40, 6, 3, 21, 25, 4]
LAND_GRID = [20, 64, 63, 110, 109, 57, 20, 63, 64, 57, 110, 109]

PH = "assets/photo/"
FC = "assets/faces/"
WK = "assets/work/"
VD = "assets/video/"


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


def shot(img, title, sub, contain=False, right=False):
    """One picture across the whole slide, with a caption box."""
    return f'''<section class="shot{' contain' if contain else ''}"><img src="{WK}{img}.jpg" alt="">
 <div class="cap{' right' if right else ''}"><b>{title}</b><span>{sub}</span></div></section>'''


def gal(kicker, title, figs, cols="c3", rows="", credit=""):
    """figs: (image, caption, made by, cover?)"""
    fs = "".join(
        f'<figure class="{"fill" if len(f) > 3 and f[3] else ""}"><img src="{WK}{f[0]}.jpg" alt="">'
        f'<figcaption>{f[1]} <i>· {f[2]}</i></figcaption></figure>' for f in figs)
    cr = f'<div class="credit">{credit}</div>' if credit else ""
    return f'''<section class="gal">{head(kicker, title)}<div class="g {cols} {rows}">{fs}</div>{cr}{frieze(FARM_RUN)}</section>'''


def bgv(name):
    """Silent looping background video. Plays when the slide opens, stops when it closes (deck.js go)."""
    return (f'<video class="bgv" src="{VD}{name}.mp4" poster="{VD}{name}.jpg" '
            f'muted playsinline loop preload="auto"></video>')


def side(name, inner, run, cls="land bottom"):
    """Dark slide: words on the left, video on the right."""
    return f'''<section class="ink vside"><div class="vs-text">{inner}{frieze(run, cls)}</div>
 <div class="vs-vid">{bgv(name)}</div></section>'''


SLIDES = []


def add(toc, html, note, ko):
    SLIDES.append(dict(toc=toc, html=html, note=note, ko=ko))


# ═════════════ TALK 13:00–13:30 ═════════════

add("Cover", f"""<section class="cover">{bgv("ranch-drone")}<div class="shade"></div>
 <div class="cover-text"><h1>Leaders Who<br>Grow with AI</h1><p class="sub">What I really use on a dairy ranch 1,000 m up a mountain</p>
 <p class="by"><b>{SPEAKER}</b><span>{EVENT}</span></p></div></section>
 <div class="cover-band">{frieze(SKY_RUN, "sky")}</div>""",
    "Hello everyone. I'm Joseph Park. I raise Jersey cows at MooMoo Ranch, about 1,000 meters up a mountain in Taebaek. Today I will only show you things I really use. I'll talk for about fifteen minutes, and then you will make your own.",
    "안녕하세요. 태백 해발 1,000미터쯤에서 저지 젖소를 키우는 무무목장 박요셉입니다. 오늘은 제가 실제로 쓰는 것만 보여 드리겠습니다. 15분쯤 이야기하고, 그다음에는 여러분이 직접 만듭니다.")

add("Opening question", side("calf", """<div class="ask-hand">✋</div>
 <h2 class="light">What is one thing<br>you would never<br>hand over to AI?</h2>""", LAND_RUN),
    "First, a question. Raise your hand if you used AI this week. … Almost everyone. Now think of one thing you would never hand over to AI. Don't say it yet. Just remember it. I'll ask you again at the end.",
    "먼저 질문입니다. 이번 주에 AI를 써 본 분 손들어 주세요. … 거의 다네요. 그럼 AI에게 절대 맡기고 싶지 않은 일을 하나 떠올려 보세요. 아직 말하지 말고 기억만 해 두세요. 끝에 다시 묻겠습니다.")

add("About me", f"""<section class="split"><div class="sp-photo">{bgv("with-cows")}</div>
 <div class="sp-text">{head("About me", "I raise cows and<br>make milk and cheese")}
 <div class="facts">
  <div><b>2023</b><span>I took over the ranch</span></div>
  <div><b>2027</b><span>From next year I will run it almost alone</span></div>
 </div>
 <p class="lead">Cows, milk, customers, accounts, government papers.<br>One person can't do it all.</p>{frieze(LAND_RUN)}</div></section>""",
    "I took over this ranch in 2023. From next year I will run it almost alone. I look after the cows, make the milk, answer customers, keep the accounts and write papers for the government. One person can't do all of that. So this year I started working with AI agents. An agent is simply an AI with one job.",
    "2023년에 이 목장을 맡았고, 내년부터는 거의 혼자 꾸려야 합니다. 소를 돌보고, 우유를 만들고, 손님에게 답하고, 장부를 쓰고, 관청 서류도 씁니다. 혼자서는 다 못 합니다. 그래서 올해 AI 에이전트와 일하기 시작했습니다. 에이전트는 쉽게 말해 맡은 일이 하나 있는 AI입니다.")

add("Four organizations", f"""<section class="paper">{head("My work", "One person, four organizations")}
 <div class="orgs">
  <div><h3>MooMoo Ranch</h3><em>CEO</em><p>Cows, milk and cheese</p><span>Agents help with orders, law and design</span></div>
  <div><h3>Yovel Co., Ltd.</h3><em>Director</em><p>Cafés</p><span>Agents help with accounts and payroll</span></div>
  <div><h3>The Fourth River</h3><em>Secretary General</em><p>A nonprofit building a youth center</p><span>Agents help with city papers and building rules</span></div>
  <div><h3>Korea Grassland Association</h3><em>Secretary General</em><p>Farmers who keep grassland</p><span>Agents help with meeting papers and plans</span></div>
 </div>
 <div class="result">The agents prepare. I read it, and I sign.</div>{frieze(FARM_RUN)}</section>""",
    "And the ranch is not my only job. I work for four organizations. I run MooMoo Ranch. I am the director of Yovel, a company with cafés. I am secretary general of The Fourth River, a nonprofit that is building a youth center. And I am secretary general of the Korea Grassland Association. Each one has accounts, papers and meetings. Agents prepare a lot of that work with me. But I read it, and I sign it.",
    "목장만 하는 것도 아닙니다. 저는 네 곳의 일을 합니다. 무무목장을 운영하고, 카페를 하는 회사 (주)요벨의 이사이고, 청소년 시설을 짓는 사단법인 네번째강의 사무국장이고, 한국초지협회 사무총장입니다. 네 곳 모두 장부와 서류와 회의가 있습니다. 그 준비를 에이전트와 함께 합니다. 하지만 읽고 서명하는 것은 저입니다.")

add("What I hand over", f"""<section class="paper">{head("What I hand over", "Four jobs I give to AI the most")}
 <div class="orgs jobs">
  <div><h3>Legal review</h3><p>Can I do this?<br>Which law says so?</p></div>
  <div><h3>Space design</h3><p>Where do the buildings and rooms go?</p></div>
  <div><h3>System design</h3><p>How do all the parts work together?</p></div>
  <div class="most"><h3>Counting orders</h3><p>How many orders came in?</p><em>Most often</em></div>
 </div>
 <div class="result">The job I give most often is the simplest one.</div>{frieze(FARM_RUN)}</section>""",
    "So what do I give to AI? It usually starts with a legal review. Can I do this, and which law says so? Then space design: where do the buildings and rooms go? Then system design: how do all the parts work together? But the job I give most often is much simpler. How many orders came in? You don't need a big job to start. Start with a small job you do again and again.",
    "그럼 저는 AI에게 무엇을 맡길까요? 보통 법률 검토부터 시작합니다. 이걸 해도 되는지, 어느 법에 그렇게 되어 있는지 봅니다. 그다음이 공간 설계, 그리고 시스템 설계입니다. 그런데 가장 자주 맡기는 일은 훨씬 단순합니다. 주문이 몇 개 들어왔는지 확인하는 일입니다. 큰일부터 시작할 필요는 없습니다. 자주 되풀이하는 작은 일부터 맡겨 보세요.")

add("Three habits", f"""<section class="paper">{head("What I do", "I only do three things")}
 <div class="cols3">
  <div class="card grn"><div class="num">1</div><h3>Write it down</h3><p>If I explain something twice, I put it in a file.</p></div>
  <div class="card blu"><div class="num">2</div><h3>Let another one check</h3><p>The AI that made it doesn't check it.</p></div>
  <div class="card red"><div class="num">3</div><h3>I say yes</h3><p>Nothing important goes out without me.</p></div>
 </div>{frieze(FARM_RUN)}</section>""",
    "When you hand over a job, you need a little preparation. It is three things. One: write it down. Two: let another one check. Three: I say yes before it goes out. That's all. Let me show you each one with something that really happened.",
    "일을 맡길 때는 준비가 조금 필요합니다. 세 가지입니다. 하나, 적어 둔다. 둘, 다른 AI가 검사한다. 셋, 나가기 전에 제가 승인한다. 이게 전부입니다. 실제로 있었던 일로 하나씩 보여 드리겠습니다.")

add("1 · AI forgets", f"""<section class="paper">{head("1 · Write it down", "A new chat doesn't know my ranch")}
 <div class="vs">
  <div class="good"><div class="lab">Monday</div><h3>"Our cows are Jerseys…"</h3><p>I explain everything.<br>The result is good.</p></div>
  <div class="bad"><div class="lab">Tuesday · new chat</div><h3>"Our cows are Jerseys…"</h3><p>I explain it all again.<br>What I forget to say, it gets wrong.</p></div>
 </div>
 <div class="result">So I put it in a file, and the AI reads the file first.</div>{frieze(FARM_RUN)}</section>""",
    "Number one, write it down. On Monday I explain my ranch to the AI, and the result is good. On Tuesday I open a new chat, and I have to explain it all again. If I forget something, the AI gets it wrong. So I put it in a file. Now the AI reads that file before it starts.",
    "첫째, 적어 둡니다. 월요일에 목장 사정을 설명하면 결과가 좋습니다. 화요일에 새 대화를 열면 처음부터 다시 설명해야 합니다. 빠뜨린 건 틀립니다. 그래서 파일에 적었습니다. 이제 AI가 일을 시작하기 전에 그 파일을 먼저 읽습니다.")

add("1 · The printer", f"""<section class="paper"><div class="twocol"><div>{head("1 · Write it down", "One mistake,<br>one new line")}
 <p class="lead">I said: "Set up this computer so it can print."</p>
 <p class="lead">The AI sent a test label to the printer.<br>There was no label paper in it.</p></div>
 <div><div class="file"><div class="fname">My note to the AI · November 8 (translated)</div><pre><i>Never print anything
unless Joseph says "print it".</i>

<u>Why:</u> On November 8 it printed
without asking. There was no
label paper.

<u>Do this:</u> Get it ready, tell me
how many pages, and ask.</pre></div></div></div>{frieze(FARM_RUN)}</section>""",
    "Here is a real one. In November I said, set up this computer so it can print. The AI thought that meant, please print. It sent a test label to the printer, and there was no label paper in it. I was upset. But instead of staying angry, I had it write this note. What not to do, why, and what to do instead. You don't need perfect rules on the first day. One mistake, one new line.",
    "실제 있었던 일입니다. 11월에 '이 컴퓨터에서 출력되게 해 놔'라고 했더니, AI가 출력하라는 말로 알아듣고 견본 라벨을 보냈습니다. 프린터에는 라벨지도 없었습니다. 화가 났지만, 화만 내지 않고 이 메모를 남기게 했습니다. 하지 말 것, 이유, 대신 할 것. 첫날부터 완벽한 규칙은 필요 없습니다. 실수 하나에 한 줄입니다.")

add("2 · Another one checks", f"""<section class="paper">{head("2 · Let another one check", "How I write a government paper")}
 <div class="chain">
  <div class="who">{face("baruch")}<b>Baruch</b><em>WRITES</em><span>Writes the first draft</span></div><i>→</i>
  <div class="who">{face("shaphan")}<b>Shaphan</b><em>COMPARES</em><span>Checks names, dates and numbers against the originals</span></div><i>→</i>
  <div class="who">{face("nathan")}<b>Nathan</b><em>SAYS NO</em><span>Reads it like the officer and looks for problems</span></div><i>→</i>
  <div class="who person"><div class="ppl">🧑‍🌾</div><b>Me</b><em>SENDS IT</em><span>I read it and I submit it</span></div>
 </div>{frieze(FARM_RUN)}</section>""",
    "Number two, let another one check. If you ask an AI to check its own work, it often says, looks great. So I use different agents. I give them names from the Bible, so they are easy to remember. Baruch writes the paper. Shaphan compares names, dates and numbers with the originals. Nathan reads it like the government officer and looks for problems. The checkers don't fix anything. They only tell me what is wrong. Then I read it, and I send it.",
    "둘째, 다른 AI가 검사합니다. 자기가 한 일을 검사하라고 하면 '좋습니다'라고 할 때가 많습니다. 그래서 에이전트를 나눕니다. 기억하기 쉽게 성경 인물 이름을 붙였습니다. 바룩이 서류를 쓰고, 사반이 이름·날짜·숫자를 원본과 대조하고, 나단이 담당 공무원처럼 읽으며 문제를 찾습니다. 검사하는 쪽은 고치지 않고 틀린 곳만 알려 줍니다. 그다음 제가 읽고 제가 냅니다.")

add("2 · November 23", side("lookout", """<div class="kicker light">November 23, 2026</div>
 <div class="quote">The paper was ready.<br>Two checkers stopped it.</div>
 <div class="chips" style="justify-content:center;margin-top:56px"><span style="background:var(--red5)">It was already accepted 5 days before</span><span style="background:var(--red5)">The floor-area numbers didn't match</span></div>""", SKY_RUN, "sky bottom"),
    "On November 23rd, Baruch wrote a form to change my business permit. The paper was ready. But two checkers stopped it. The change was already accepted five days before, and the floor-area numbers were different in different papers. Without the checkers, I would have sent it.",
    "11월 23일에 바룩이 영업신고 변경 서류를 썼습니다. 서류는 다 됐습니다. 그런데 검사자 둘이 막았습니다. 그 변경은 이미 5일 전에 수리되어 있었고, 면적 숫자도 서류마다 달랐습니다. 검사자가 없었다면 그대로 냈을 겁니다.")

add("3 · I say yes", f"""<section class="paper">{head("3 · I say yes", "Four times the AI must stop and ask me")}
 <div class="gates">
  <div><div><b>Money</b><span>Paying, ordering, sending money</span></div></div>
  <div><div><b>Law</b><span>The AI finds the law. A person decides.</span></div></div>
  <div><div><b>Words going out</b><span>Emails, posts, answers to customers</span></div></div>
  <div><div><b>Things I can't undo</b><span>Deleting, signing, printing</span></div></div>
 </div>{frieze(FARM_RUN)}</section>""",
    "Number three, I say yes. There are four times when the AI must stop and ask me. When money goes out. When we decide what the law means. When words go out to other people. And when I can't undo it. I call these hard gates. The gate stays closed until a person opens it. Please remember this word. You will use it in the workshop.",
    "셋째, 제가 승인합니다. AI가 꼭 멈추고 저에게 물어야 할 때가 네 번 있습니다. 돈이 나갈 때, 법의 뜻을 정할 때, 다른 사람에게 말이 나갈 때, 되돌릴 수 없을 때. 저는 이것을 하드게이트라고 부릅니다. 사람이 열어야 열리는 문입니다. 실습에서 쓸 말이니 기억해 주세요.")

add("Who I really work with", f"""<section class="paper">{head("Nov 4 – Dec 19 · 35 days of work logs", "I made 73 agents. I keep calling these six.")}
 <div class="six">
  <div>{face("ezra")}<b>Ezra</b><span>Reads the law for me</span><em>28 days</em></div>
  <div>{face("shemaiah")}<b>Shemaiah</b><span>Decides where files go</span><em>26 days</em></div>
  <div class="ck">{face("huram")}<b>Huram</b><span>Checks pictures</span><em>17 days</em></div>
  <div>{face("baruch")}<b>Baruch</b><span>Writes papers</span><em>11 days</em></div>
  <div class="ck">{face("shaphan")}<b>Shaphan</b><span>Compares with originals</span><em>11 days</em></div>
  <div class="ck">{face("nathan")}<b>Nathan</b><span>Looks for problems</span><em>10 days</em></div>
 </div>
 <div class="result">Three of the six only check.</div>{frieze(FARM_RUN)}</section>""",
    "So how many agents do I have? Seventy-three. That sounds great. But yesterday I had the AI count my work logs. These are the six I called on ten days or more. Ezra reads the law. Shemaiah is my librarian. He decides where files go. Huram checks pictures. And you know the other three. Look: three of the six only check. And many of the seventy-three, I almost never call.",
    "그럼 제 에이전트는 몇일까요? 일흔셋입니다. 대단해 보이지요. 그런데 어제 AI에게 작업 기록을 세어 보게 했더니, 열흘 이상 부른 건 이 여섯입니다. 에스라는 법을 읽고, 스마야는 사서라서 파일 자리를 정하고, 후람은 그림을 검사합니다. 나머지 셋은 아까 보셨지요. 여섯 가운데 셋은 검사만 합니다. 그리고 일흔셋 중 많은 수는 거의 부르지 않습니다.")

add("What didn't work", f"""<section class="paper">{head("What didn't work", "I made about 25 agents in one day")}
 <div class="vs">
  <div class="bad"><div class="lab">November 22</div><h3>About 25 new agents</h3><p>Not one job was finished.</p></div>
  <div class="good"><div class="lab">After that</div><h3>One job, to the end</h3><p>Finish one job first.<br>Then think about adding more.</p></div>
 </div>{frieze(FARM_RUN)}</section>""",
    "This was my mistake. On November 22nd I made about twenty-five agents in one day. But not one job was finished from start to end. Now I finish one job first. So today, please don't try to make many. Make a few, and finish.",
    "제 실수입니다. 11월 22일 하루에 에이전트를 스물다섯쯤 만들었습니다. 그런데 처음부터 끝까지 마친 일은 하나도 없었습니다. 지금은 한 가지 일을 먼저 끝냅니다. 오늘 여러분도 많이 만들려고 하지 마세요. 조금 만들고 끝까지 해 보세요.")

add("Labels", gal("What we made", "Labels for the milk we sell",
    [("label", "Milk bottle labels, front and back", "I chose the design"), ("goods", "Ranch goods", "design pictures", 1)], cols="c2"),
    "Now, two things we made this way. First, labels for our milk. The AI draws them and makes the file for the print shop. But we changed the design many times, and I was the one who said, no, not this one, until it was right.",
    "이렇게 만든 것 두 가지를 보여 드리겠습니다. 먼저 우유 라벨입니다. AI가 그리고 인쇄소에 보낼 파일도 만듭니다. 하지만 디자인은 여러 번 바꿨고, 마음에 들 때까지 '아니, 이건 아니야'라고 말한 건 저였습니다.")

add("Space design", f"""<section class="film">{bgv("dairy-3d")}
 <div class="cap top"><b>Space design</b> Our dairy building, in 3D from the drawings</div></section>""",
    "Second, space design. This is the dairy building we want to build. It is not built yet. The agents made the drawings, and this film comes from those drawings. Milk comes in here. It is heated, bottled and sent out. Visitors walk on the upper floor and look down through the glass. I can walk through the building before I spend any money, and say, no, move this wall. The agents draw. I decide.",
    "둘째는 공간 설계입니다. 앞으로 지으려는 유가공 건물입니다. 아직 짓지 않았습니다. 에이전트들이 도면을 그렸고, 이 영상은 그 도면으로 만들었습니다. 우유가 들어와서 살균하고, 병에 담고, 내보냅니다. 방문객은 위층을 걸으며 유리창 너머로 내려다봅니다. 돈을 쓰기 전에 건물 안을 미리 걸어 보고 '아니, 이 벽은 옮기자'고 말할 수 있습니다. 그리는 건 에이전트, 정하는 건 저입니다.")

add("Click, stitch, hard gate", f"""<section class="paper">{head("From the book Sugo Inryu by Song Gil-young", "Three kinds of work")}
 <div class="cols3">
  <div class="card grn">{icon(91)}<h3 style="margin-top:20px">Click</h3><p>AI does it.<br>First drafts, sorting, comparing.</p></div>
  <div class="card blu">{icon(99)}<h3 style="margin-top:20px">Stitch</h3><p>I do it by hand.<br>Looking after cows, meeting people.</p></div>
  <div class="card red">{icon(6)}<h3 style="margin-top:20px">Hard gate</h3><p>A person says yes.<br>Money, law, words going out.</p></div>
 </div>{frieze(LAND_RUN)}</section>""",
    "There is a Korean book called Sugo Inryu, by Song Gil-young. Sugo means effort, the trouble you take to do something well. The book says that when AI makes everything easy, your own effort becomes more valuable. So I put my work in three boxes. Click: AI does it. Stitch: I do it by hand, slowly, like sewing. Hard gate: a person says yes. You will use these three boxes in a few minutes.",
    "송길영 작가의 『수고인류』라는 책이 있습니다. 수고는 어떤 일을 잘하려고 들이는 애를 말합니다. AI로 모든 게 쉬워질수록 내가 직접 들인 수고가 더 귀해진다는 이야기입니다. 그래서 저는 일을 세 칸에 나눕니다. 딸깍은 AI가 합니다. 한 땀은 제가 손으로 천천히, 바느질하듯 합니다. 하드게이트는 사람이 승인합니다. 잠시 뒤 여러분도 이 세 칸을 씁니다.")

add("What a leader does", f"""<section class="paper">{head("A leader", "AI can do the work.<br>It can't take responsibility.")}
 <div class="cols3" style="margin-top:44px">
  <div class="card"><h3>Divide</h3><p>Who does what? Where does it stop?</p></div>
  <div class="card"><h3>Ask</h3><p>"Is this right?" You need to know the work to ask.</p></div>
  <div class="card"><h3>Sign</h3><p>Put your own name on it.</p></div>
 </div>{frieze(LAND_RUN)}</section>""",
    "So what does a leader do? Three things. Divide: decide who does what. Ask: is this right? To ask that, you need to know the work yourself. I worked as a shepherd and I studied veterinary medicine, so when the AI says something strange about a cow, I can notice. That is why you should still study. And sign. When a paper goes out, it has my name on it, not the AI's name.",
    "그럼 리더는 무엇을 할까요? 세 가지입니다. 나눕니다. 누가 무엇을 할지 정합니다. 묻습니다. '이게 맞나?' 그걸 물으려면 그 일을 알아야 합니다. 저는 목동으로 일했고 수의학을 공부해서, AI가 소에 대해 이상한 말을 하면 알아챌 수 있습니다. 그래서 여러분은 계속 공부해야 합니다. 그리고 이름을 겁니다. 서류가 나갈 때는 AI 이름이 아니라 제 이름이 적힙니다.")

add("Closing", side("hand", """<div class="quote">What was the one thing<br>you would never hand over?<small>That is your stitch.</small></div>""", LAND_RUN),
    "Now, do you remember the one thing you would never hand over to AI? Would two or three people like to tell us? … Thank you. That is your stitch. Let AI do the clicks, and use the time you save for that. Any questions before we start?",
    "처음에 떠올린, AI에게 절대 맡기고 싶지 않은 일, 기억하시나요? 두세 분만 말씀해 주시겠어요? … 고맙습니다. 그게 여러분의 한 땀입니다. 딸깍은 AI에게 맡기고, 아낀 시간은 거기에 쓰세요. 시작하기 전에 질문 있으신가요?")

# ═════════════ WORKSHOP 13:30–17:00 ═════════════

add("Workshop", divider("Lab", "Now you make one", "One team · three agents · one mission", MAKE_GRID, "make"),
    "Now it's your turn. Please find your name on the team list, and sit with your team.",
    "이제 여러분 차례입니다. 팀 명단에서 이름을 찾아 팀끼리 앉아 주세요.")

TEAM_CARDS = "".join(f'<div class="tm {"a" if n < 6 else "b"}"><div class="th"><b>Team {n}</b><span>Mission {"A" if n < 6 else "B"}</span></div><div class="names" data-team="{n}"></div></div>' for n in range(1, 11))
add("Your team", f"""<section class="paper">{head("Teams 1–5: Mission A · Teams 6–10: Mission B", "Find your team")}
 <div class="teams">{TEAM_CARDS}</div></section>""",
    "Here are the teams. Teams one to five have Mission A. Teams six to ten have Mission B. Donghae students, please draw a number and join that team. Then say hello to each other.",
    "팀 명단입니다. 1팀부터 5팀은 미션 A, 6팀부터 10팀은 미션 B입니다. 동해 청소년들은 번호를 뽑아서 그 팀으로 가 주세요. 그리고 서로 인사해 주세요.")

add("Timetable", f"""<section class="paper">{head("Today", "Finish one mission")}
 <div class="tt">
  <div><span class="t">13:30–13:50</span><b>Team, roles, mission</b><span class="o">Choose Mission A or B</span></div>
  <div><span class="t">13:50–14:15</span><b>Worksheet 1 · Three boxes</b><span class="o">Click / Stitch / Hard gate</span></div>
  <div><span class="t">14:15–14:45</span><b>Worksheet 2 · Agent cards</b><span class="o">One card for each agent</span></div>
  <div><span class="t">14:45–15:00</span><b>Break</b><span class="o"></span></div>
  <div><span class="t">15:00–16:10</span><b>Worksheet 3 · Run, check, fix</b><span class="o">Your first result</span></div>
  <div><span class="t">16:10–16:30</span><b>Get ready to present</b><span class="o"></span></div>
  <div><span class="t">16:30–17:00</span><b>Presentations</b><span class="o">2 minutes per team</span></div>
 </div>{frieze(FARM_RUN)}</section>""",
    "This is our afternoon. The longest part is Worksheet 3, where you run your agents, check the result and fix it. At half past four, each team presents for two minutes.",
    "오후 시간표입니다. 가장 긴 시간은 워크시트 3, 돌리고 검사하고 고치는 시간입니다. 4시 30분부터 팀마다 2분씩 발표합니다.")

add("Three roles", f"""<section class="paper">{head("Roles", "Each person makes one agent")}
 <div class="cols3">
  <div class="card red"><h3>Owner</h3><p>Remembers why we do this.<br>Says yes at the hard gate.</p><p><b>Makes agent 1</b></p></div>
  <div class="card grn"><h3>Designer</h3><p>Decides the order of work.<br>Helps write the cards.</p><p><b>Makes agent 2</b></p></div>
  <div class="card blu"><h3>Checker</h3><p>Looks for mistakes.<br>Doesn't fix them.</p><p><b>Makes the checking agent</b></p></div>
 </div>{frieze(FARM_RUN)}</section>""",
    "Each person has a role and makes one agent. The owner and the designer make agents that do the work. The checker makes the agent that checks. If your team has a fourth person, they look up the real sources. University students, please lead the team, and make sure the younger members' ideas are in the result.",
    "한 사람이 역할 하나를 맡고 에이전트를 하나씩 만듭니다. 오너와 설계자는 일하는 에이전트를, 검증자는 검사하는 에이전트를 만듭니다. 네 번째 사람이 있으면 실제 출처를 찾아봅니다. 대학생은 팀을 이끌면서 청소년 팀원의 생각이 결과물에 꼭 들어가게 해 주세요.")

add("Choose a mission", f"""<section class="paper">{head("Mission", "Two missions")}
 <div class="vs">
  <div><div class="lab">Mission A · A sheep farm</div><h3>Can guests sleep here?</h3><p>Open, wait or stop?<br>Tell the farmer what to do first on Monday morning.</p></div>
  <div><div class="lab">Mission B · MooMoo Ranch</div><h3>Will they order again?</h3><p>A customer buys our milk for the first time.<br>Make a 30-day plan.</p></div>
 </div>
 <div class="result">Teams 1–5 take A. Teams 6–10 take B.</div>{frieze(FARM_RUN)}</section>""",
    "There are two missions, and both come from real farms. Mission A is a sheep farm. Guests want to sleep in its small cabins. Can they? Mission B is my ranch. Someone buys our milk for the first time. How do we make them want to order again? Teams one to five take A, and teams six to ten take B.",
    "미션은 두 가지이고, 둘 다 실제 목장 이야기에서 왔습니다. 미션 A는 양 목장입니다. 손님들이 작은 오두막에서 자고 싶어 합니다. 그래도 될까요? 미션 B는 우리 목장입니다. 우리 우유를 처음 산 손님이 다시 주문하고 싶게 하려면 어떻게 할까요? 절반은 A, 절반은 B를 맡습니다.")

add("Mission A", f"""<section class="paper ms">{head("Mission A", "Can guests sleep here?")}
 <div class="ms-do">Tell the farmer: open, wait or stop? Then write what to do first on Monday morning.</div>
 <div class="ms-cols"><div><h3>What we know</h3><ul><li>Four small cabins. Day visitors use them now.</li><li>City records list some small buildings as “farm experience rooms”. None are places to sleep.</li><li>The farmer isn't sure if the cabins are in those records.</li><li>Two kinds of land: its own, and mountain land rented from the government.</li><li>Its own land is not on an old list of grassland.</li></ul></div>
 <div><h3>Hand in one page</h3><ol><li>Our answer, and one reason</li><li>Three facts, three things we don't know</li><li>Two possible ways to open</li><li>Monday list: who to ask, what to ask</li><li>Guest steps, from booking to going home</li></ol></div></div>
 <div class="ms-rule"><b>Rules</b> Show the source for every law (law.go.kr). No source? Write “needs checking”.</div></section>""",
    "This is based on a real case, but I changed some details, so please don't look for the farm. The farmer wants to open in May. Read what we know, and be careful. Some facts look like an answer, but they are not. I will play the farmer. Each team can ask me three questions. And please don't call or email any office or farm.",
    "실제 사례를 바탕으로 했지만 일부를 바꾸었으니 어느 목장인지 찾지 말아 주세요. 사장님은 5월에 열고 싶어 합니다. 아는 것을 읽되 조심하세요. 답처럼 보이지만 답이 아닌 사실이 있습니다. 제가 목장 사장님 역할을 합니다. 팀마다 세 번 물을 수 있습니다. 관청이나 목장에 연락하지는 마세요.")

add("Mission B", f"""<section class="paper ms">{head("Mission B", "Will they order again?")}
 <div class="ms-do">A customer buys our milk for the first time. Make a 30-day plan so they want to order again.</div>
 <div class="ms-cols"><div><h3>What we know</h3><ul><li>Milk: 500 ml × 2 is 10,000 won, 1 L × 2 is 17,000 won</li><li>Grilling cheese 100 g: 20,000 won</li><li>Evening set: 65,000 won</li><li>Regular milk delivery is possible.</li><li>Orders come through Naver Smart Store. Milk must stay cold on the way.</li></ul></div>
 <div><h3>Hand in one page</h3><ol><li>One customer: who, and why did they buy?</li><li>Plan for day 1, 3, 7, 14 and 30</li><li>Three short messages in Korean</li><li>One small card for the box</li><li>One number to check if it worked</li></ol></div></div>
 <div class="ms-rule"><b>Rules</b> No discounts. No health claims. No invented reviews or numbers. Joseph has 30 minutes a week.</div></section>""",
    "This is my own ranch, and these are our real prices. From next year I will work almost alone, so your plan must fit in thirty minutes a week. No discounts, and please don't say our milk is good for your health. Each team can ask me three questions. If I like your idea, I may really use it.",
    "우리 목장 이야기이고 실제 가격입니다. 내년부터는 거의 혼자 일하니 계획은 일주일 30분 안에 할 수 있어야 합니다. 할인은 하지 않고, 우유가 건강에 좋다는 말도 쓰지 않습니다. 팀마다 세 번 물을 수 있습니다. 마음에 들면 실제로 써 볼 수도 있습니다.")

add("Worksheet 1", f"""<section class="paper">{head("Worksheet 1", "Put your work in three boxes")}
 <div class="cols3">
  <div class="card grn"><h3>Click</h3><p>AI does it</p><p>e.g. find similar events, write three draft posts</p></div>
  <div class="card blu"><h3>Stitch</h3><p>We do it ourselves</p><p>e.g. talk to people, take photos, choose the idea</p></div>
  <div class="card red"><h3>Hard gate</h3><p>A person says yes</p><p>e.g. spending money, posting online</p></div>
 </div>
 <div class="result">Don't leave the Stitch box empty.</div>{frieze(FARM_RUN)}</section>""",
    "Write down all the work in your mission and put it in the three boxes. Your agents' jobs come from the Click box. Please don't leave the Stitch box empty. If it's empty, where are you in this mission?",
    "미션에 필요한 일을 다 적고 세 칸에 나누세요. 에이전트가 할 일은 딸깍 칸에서 고릅니다. 한 땀 칸은 비워 두지 마세요. 비어 있으면 이 미션에 여러분은 어디 있나요?")

add("Worksheet 2", f"""<section class="paper"><div class="twocol"><div>{head("Worksheet 2", "Write a card<br>for each agent")}
 <p class="lead">The same three things:<br><b>1.</b> Write down the job and the rules<br><b>2.</b> Say what to check<br><b>3.</b> Say where to stop</p>
 <p class="lead">Paste it at the top of a new chat.<br>Any AI tool is fine. Any language is fine.</p></div>
 <div><div class="file"><div class="fname">Agent card</div><pre><i>You are [name]. Your job is [one sentence].</i>

<u>1. Job and rules</u>
- Do it in this order: …
- Give me [a table / a list / 300 words].
- If you don't know, don't make it up.
  Write "needs checking".
<u>2. Check before you finish</u>
- Check [what] again and show me.
<u>3. Stop and ask a person</u>
- Never do [ ]. Ask us first.</pre></div></div></div>{frieze(FARM_RUN)}</section>""",
    "Worksheet 2 is the agent card. It's the same three things: write it down, check, and stop. Copy this from the practice guide and fill in the blanks. Then paste it at the top of a new chat. That's all. Now you have an agent. Keep this line: if you don't know, don't make it up.",
    "워크시트 2는 에이전트 카드입니다. 아까 본 세 가지 그대로입니다. 적어 두기, 확인하기, 멈추기. 실습 안내서에서 복사해 빈칸을 채우고 새 대화 맨 위에 붙여 넣으세요. 그게 전부입니다. 이제 에이전트가 생겼습니다. '모르면 지어내지 말 것', 이 줄은 꼭 남겨 두세요.")

add("The checking agent", f"""<section class="paper"><div class="twocol"><div>{head("Worksheet 2", "The checker uses<br>a different chat")}
 <p class="lead">Paste in only the result.<br>It can say three things:</p>
 <div class="chips"><span>Pass</span><span>Fix</span><span style="border-color:var(--red);color:var(--red)">Stop</span></div></div>
 <div><div class="file"><div class="fname">Checking agent card</div><pre><i>You are a checker.
Don't rewrite. Only tell me what is wrong.</i>

- Are the facts, names and numbers right?
- Is anything made up?
- Is anything missing?

Say <i>Pass, Fix or Stop</i>,
and give one reason for each problem.</pre></div></div></div>{frieze(FARM_RUN)}</section>""",
    "The checking agent needs a different chat. In the same chat, the AI often likes its own work too much. Open a new chat, paste this card, then paste only the result. But remember, the checker is also an AI. It can be wrong too, so please look up important facts yourselves.",
    "검사하는 에이전트는 다른 대화에서 만듭니다. 같은 대화에서는 AI가 자기가 한 일을 너무 좋게 볼 때가 많습니다. 새 대화를 열고 이 카드를 붙인 다음, 결과만 붙여 넣으세요. 다만 검사자도 AI라서 틀릴 수 있습니다. 중요한 사실은 직접 찾아서 확인하세요.")

add("Mission A agents", f"""<section class="paper ms">{head("Worksheet 2 · Mission A", "Three agents for Mission A")}
 <div class="cols3"><div class="card grn"><h3>Rule Finder</h3><p class="who-does">Owner</p><p>Find the laws that matter when guests sleep on a farm. Give the source.</p><p class="stop"><b>Stop</b> Never say “legal” or “illegal”.</p></div><div class="card blu"><h3>Guest Planner</h3><p class="who-does">Designer</p><p>Plan one night, from booking to going home. Mark what is ready.</p><p class="stop"><b>Stop</b> Never open bookings or take money.</p></div><div class="card red"><h3>Checker</h3><p class="who-does">Checker · different chat</p><p>Is every law real? Is a guess written like a fact?</p><p class="stop"><b>Stop</b> A person looks up the key fact.</p></div></div>
 <div class="result">The full cards are on your paper. Add your own rules.</div></section>""",
    "If you have Mission A, these are your three agents. The Rule Finder looks for laws, the Guest Planner plans one night, and the Checker reads only the result. Open the law website yourselves and look at the most important fact.",
    "미션 A 팀의 에이전트 셋입니다. 법 찾는 에이전트, 손님의 하룻밤을 짜는 에이전트, 결과만 읽는 검사 에이전트입니다. 가장 중요한 사실은 법령 사이트를 직접 열어 확인하세요.")

add("Mission B agents", f"""<section class="paper ms">{head("Worksheet 2 · Mission B", "Three agents for Mission B")}
 <div class="cols3"><div class="card grn"><h3>Customer Finder</h3><p class="who-does">Owner</p><p>Describe one first-time customer. Why may they not come back? Mark every guess.</p><p class="stop"><b>Stop</b> Never use a real name, number or review.</p></div><div class="card blu"><h3>Message Writer</h3><p class="who-does">Designer</p><p>Write the 30-day plan, three messages and one box card.</p><p class="stop"><b>Stop</b> Never send a message.</p></div><div class="card red"><h3>Checker</h3><p class="who-does">Checker · different chat</p><p>Are the prices right? Any health claim, discount or invented fact?</p><p class="stop"><b>Stop</b> A person reads the messages aloud.</p></div></div>
 <div class="result">The full cards are on your paper. Add your own rules.</div></section>""",
    "If you have Mission B, these are your three agents. The Customer Finder thinks about one customer, the Message Writer makes the plan and the messages, and the Checker looks for wrong prices and invented facts. Don't send anything. Read the messages aloud before you say yes.",
    "미션 B 팀의 에이전트 셋입니다. 손님을 그려 보는 에이전트, 계획과 메시지를 쓰는 에이전트, 틀린 가격과 지어낸 말을 찾는 검사 에이전트입니다. 실제로 보내지는 마세요. 승인하기 전에 메시지를 소리 내어 읽어 보세요.")

add("Safety rules", f"""<section class="paper">{head("Before you start", "Four rules")}
 <div class="gates">
  <div><div><b>No personal information</b><span>No real names, phone numbers or passwords</span></div></div>
  <div><div><b>Teenagers don't sign up</b><span>Use a university teammate's screen together</span></div></div>
  <div><div><b>Ask before you share</b><span>No photos or work of teenagers without consent</span></div></div>
  <div><div><b>AI results are drafts</b><span>Check them before you use them</span></div></div>
 </div>{frieze(FARM_RUN)}</section>""",
    "Four rules before you start. No personal information. High-school students, please don't make new accounts. Use a university teammate's screen together. Don't share photos or work of teenagers without consent. And everything from AI is a draft until you check it.",
    "시작하기 전에 네 가지 규칙입니다. 개인정보는 넣지 않습니다. 청소년은 새로 가입하지 말고 대학생 팀원 화면으로 함께 합니다. 청소년의 사진과 결과물은 동의 없이 공유하지 않습니다. AI가 만든 것은 확인하기 전까지 모두 초안입니다.")

add("Worksheet 3", f"""<section class="paper">{head("Worksheet 3 · 70 minutes", "Run it, check it, fix it")}
 <div class="chain">
  <div class="who"><div class="ppl">1</div><b>No card</b><span>Ask without the card. Save the result.</span></div><i>→</i>
  <div class="who"><div class="ppl">2</div><b>With card</b><span>Ask again with your card. What changed?</span></div><i>→</i>
  <div class="who"><div class="ppl">3</div><b>Check</b><span>Give the result to the checker.</span></div><i>→</i>
  <div class="who person"><div class="ppl">4</div><b>Add one line</b><span>Add one rule to the card. Run it again.</span></div>
 </div>
 <div class="result">Write down one mistake the AI made. You will tell us about it.</div>{frieze(FARM_RUN)}</section>""",
    "First, ask without the card and save the result. Then ask again with your card. See what changed. Give the result to the checker. When you find a mistake, add one line to your card and run it again. Remember my printer? One mistake, one new line. Write down one mistake the AI made, because I will ask you about it.",
    "먼저 카드 없이 시켜 보고 결과를 저장합니다. 그다음 카드를 넣고 다시 시켜서 무엇이 달라졌는지 봅니다. 결과를 검사자에게 줍니다. 틀린 곳이 나오면 카드에 한 줄을 더하고 다시 돌립니다. 제 프린터 이야기 기억하시지요? 실수 하나에 한 줄입니다. AI가 한 실수 하나를 적어 두세요. 나중에 묻겠습니다.")

add("Presentations", f"""<section class="paper">{head("Presentations · 2 minutes per team", "Tell us four things")}
 <ul style="margin-top:50px"><li>What did you make, and why?</li><li>What did AI do, and what did you do yourselves?</li><li>What did the AI get wrong, and how did you find it?</li><li>"We put our name on this because …"</li></ul>{frieze(FARM_RUN)}</section>""",
    "Two minutes per team, four things. What you made and why. What AI did and what you did. One mistake the AI made, and how you found it. And last, finish this sentence: we put our name on this because. I am most interested in number three.",
    "팀마다 2분, 네 가지입니다. 무엇을 왜 만들었는지. AI가 한 일과 여러분이 한 일. AI가 한 실수 하나와 그걸 어떻게 찾았는지. 마지막으로 '우리는 이 결과물에 이름을 겁니다. 왜냐하면…' 문장을 완성해 주세요. 저는 세 번째가 가장 궁금합니다.")

add("Why I do this", f"""<section class="paper">{head("Why I do this", "Earth Care. People Care.")}
 <div class="orgs jobs why">
  <div><h3>MooMoo Ranch</h3><p>We let cows be cows.<br>Grass and hay, no grain.</p></div>
  <div><h3>The Fourth River</h3><p>To protect the grassland next to our ranch.</p></div>
  <div><h3>Korea Grassland Association</h3><p>To protect grassland, and the rights of the people who made it.</p></div>
 </div>
 <div class="result">Earth Care + People Care = Creation Care</div>{frieze(FARM_RUN)}</section>""",
    "Before I finish, let me tell you why I do all this. People ask me, why do you run a ranch, and work for a nonprofit, and start an association? It looks like three different jobs. For me it is one. My calling in life is one line: Earth Care, People Care. Together, that is Creation Care. That is why I lead MooMoo Ranch. Cows are made to eat grass. So we let cows be cows. They eat grass, and hay in winter. No grain. That is good for the land, and good for the people who drink the milk. That is why I became Secretary General of The Fourth River. I wanted to protect the grassland right next to our ranch. And that is why I started the Korea Grassland Association with other farmers. From 1995 to 2022, Korea lost more than half of its grassland. Grassland does not make itself. People cleared the land, planted the grass and cared for it for many years. I want to protect the grassland, and the rights of the people who made it. Taking care of the grass, raising cows the way cows should live, it all goes back to one thing: Creation Care. It means restoring the order of creation. That is the mission of my life. This is the problem I want to solve. AI agents did not give it to me. They help me because I already had it.",
    "마치기 전에, 제가 왜 이 일들을 하는지 말씀드리겠습니다. 사람들이 묻습니다. 왜 목장을 하면서 사단법인 일도 하고 협회까지 만들었느냐고요. 서로 다른 세 가지 일처럼 보이지만, 저에게는 하나입니다. 제 삶의 소명은 한 줄입니다. 사람을 살리고 땅을 살리는 삶. 영어로는 Earth Care, People Care이고, 이 둘을 합하면 Creation Care, 곧 창조세계를 돌보는 일입니다. 그래서 무무목장 대표로 있습니다. 소는 풀을 먹도록 지어졌습니다. 그래서 소를 소답게 키웁니다. 풀을 먹이고, 겨울에는 건초를 먹입니다. 곡물 사료는 먹이지 않습니다. 그것이 땅을 살리고, 그 우유를 마시는 사람을 살립니다. 그래서 사단법인 네번째강 사무국장을 맡았습니다. 목장과 붙어 있는 초지를 지키고 싶었습니다. 그래서 다른 목장들과 함께 한국초지협회를 만들었습니다. 1995년부터 2022년 사이에 우리나라 초지는 절반 넘게 사라졌습니다. 초지는 저절로 생기지 않습니다. 누군가 땅을 일구고 풀씨를 뿌리고 오랫동안 가꾼 것입니다. 그 초지를 지키고, 초지를 만든 초지조성인들의 권리를 지키고 싶습니다. 초지를 관리하는 것도, 소를 소답게 키우는 것도 결국 하나입니다. 창조질서의 회복. 이것이 제 삶의 미션이고, 제가 해결하고 싶은 문제입니다. 이 문제는 AI 에이전트가 준 것이 아닙니다. 저에게 이 문제가 먼저 있었기 때문에 에이전트가 도움이 되는 것입니다.")

add("One last thing", side("walk", """<div class="quote last">No problem you want to solve?<br><b>AI agents are no use to you.</b></div>
 <div class="quote last">A problem, but slow to act?<br><b>You don't need them either.</b></div>
 <div class="last-do">Find your problem. Start today.</div>""", LAND_RUN),
    "So, one last thing for you. AI can do a great many jobs, and it is very good at them. But if a leader has no problem they want to solve, AI is no use to them. And if a leader has a problem but doesn't act quickly, they don't need AI agents either. The problem has to be yours. The first step has to be yours. So find the problem you really want to solve, and start today.",
    "그래서 여러분께 마지막으로 한마디만 하겠습니다. AI가 아무리 많은 일을 처리해 주고 뛰어난 능력을 가졌더라도, 해결하고 싶은 문제가 없는 리더에게는 아무 쓸모가 없습니다. 해결하고 싶은 문제가 있더라도 빠르게 실행하지 못하는 리더에게도 AI 에이전트는 필요가 없습니다. 문제는 여러분의 것이어야 하고, 첫걸음도 여러분이 떼야 합니다. 정말 해결하고 싶은 문제를 찾고, 오늘 시작하세요.")

add("Thank you", f"""<section class="cover">{bgv("jersey-grazing")}<div class="shade"></div>
 <div class="cover-text"><h1>Thank you</h1><p class="sub">Write it down. Let another one check. Say yes yourself.</p>
 <p class="by"><b>{SPEAKER}</b><span>moomooranch.net</span></p></div></section>
 <div class="cover-band">{frieze(LAND_RUN, "land")}</div>""",
    "Thank you, everyone. Write it down. Let another one check. And say yes yourself. If you come to the ranch, I'll introduce you to the cows.",
    "모두 고맙습니다. 적어 두고, 다른 AI가 검사하게 하고, 승인은 직접 하세요. 목장에 오시면 소를 소개해 드리겠습니다.")
