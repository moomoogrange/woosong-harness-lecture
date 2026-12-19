# 실습 시작 페이지: practice/README*.md 와 customers.md 를 읽어 복사 단추가 있는 한 쪽을 만든다.
# 쓰는 법: python3 src/build_start.py [나올 파일]   (카드 글은 README 에서만 고친다)
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent; P = R / "practice"
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else P / "start.html"
plain = lambda s: re.sub(r"\*\*|`", "", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)).strip()

def mission(md, m, ko):
    t = re.search(rf"### (?:Mission|미션) {m} · (.+?)\n(.*?)(?=\n### |\n## )", md, re.S)
    title, body = t[1], t[2]
    cards = re.findall(r"\*\*(\d) · (.+?)\*\*\n\n```\n(.*?)```", body, re.S)
    assert len(cards) == 3, (m, len(cards))
    brief = re.split(r"\n\*\*(?:Customer cards|고객 카드)|\n\*\*1 · |\nJoseph (?:plays|is) the farmer|\n박요셉 대표가 목장", body)[0]
    return dict(title=title, ask=re.search(r"^\*\*(.+?)\*\*$", body, re.M)[1], brief=plain(brief),
                cards=[dict(name=re.sub(r" \((.+)\)$", "", n), who=re.search(r"\((.+)\)$", n)[1], text=c.strip()) for _, n, c in cards])

D = {}
for lang, f in (("en", "README.md"), ("ko", "README.ko.md")):
    md = (P / f).read_text()
    D[lang] = {m: mission(md, m, lang == "ko") for m in "AB"}
cu = re.split(r"\n## \d+\. ", (P / "mission-b/customers.md").read_text())[1:]
people = [dict(name=c.split("\n")[0], text=plain(re.split(r"\n(?:# |---|## )", c)[0])) for c in cu]
assert len(people) == 20
D["people"] = dict(en=people[:10], ko=people[10:])

T = {
"en": dict( pickAB="Tap A or B first", more300="Pick from 300 more", cpa="Copy the Record Reader", nc="New chat", pa="Paste", home="Start", start="Start", next="Next", back="Back", close="Close", again="Add a rule to our agent", harp="You just built one.",
 job=dict(A0="Finds the laws to check.", A1="Plans one night for a guest.", A2="Looks for mistakes. Never fixes them.", B0="Guesses why they don't come back.", B1="Writes a 30-day plan and messages.", B2="Looks for mistakes. Never fixes them."),title="Make your own AI agents", sub="Use ChatGPT or any AI chat you already have.", how="Press Copy. Open a new chat. Paste. That's it.",
 teen="Under 18? Use a university teammate's screen.",
 w="Read a real building record", wp="Look up the building we are in now: Donghae Youth Center.",
 w1="Open the record", wb="Open the record", w2="Copy the words on that page, or take a screenshot.", w3="Paste it in a new chat. Then add the record or a screenshot.", w4="Check one number yourself.",
 wt="""You are an AI agent. Your name is "Record Reader". You have one job.

[YOUR CARD]
Job: Read the Korean land and building record I give you and explain it in easy English.
- Make a table: what it is, what the record says, what it means.
- Include address, use, floors, total floor area, and the date it was approved for use.
- Use only the record I give you. If something is not there, write "not in the record".
- Then write three things this record cannot tell us.
Stop and ask a person: Never say a building is legal, safe, or OK to use. Say who to ask.

Say "Ready. Give me the record." and wait for me.""",
 more="Try a school or a city hall next. Don't look up a friend's home.", lawA="Farm A is a changed story, so you can't find it on the site. But you can use what you learned: a building record shows what a building may be used for.",
 s1="Choose your mission", s1p="Teams 1–5: A. Teams 6–10: B.", read="Read the mission", person="Pick one customer", personp="Computer-made people, not real.", nop="No one yet",
 s2="First, ask with no agent", s2p="Keep this answer. You will compare it later.",
 s3="Now, your agents", s3p="One agent, one job, one new chat.",
 mine="Our team's rules", ph=["Example: Use easy words. Make the table short.", "Example: Only plan what one person can do."],
 s4="Check it in a new chat", s4p="Paste the checker first. Then paste your result.", ph3="Example: Check every number again.",
 s5="Add one rule. Run it again.", s5p="What did the AI get wrong? Make a rule so it won't happen again.", mistake="One mistake the AI made", mph="You will tell us about it.",
 har=["Rules","Check","A person says yes","= a harness"],
 s6="Show it on one page", s6p="Canva or paper. Two minutes.",
 four=["What we made, and why","What AI did, what we did","What AI got wrong","“We put our name on this because …”"],
 copy="Copy", done="Copied. Now paste it in a new chat.", fail="Please select the text below and copy it.", see="See the text", open="Open a chat", safety="No real names, phone numbers or passwords.", agent="Agent", saved="Your words stay in this browser only.",
 p=dict(you="You are an AI agent on our team. Your name is", one="You have one job.", facts="MISSION", rules="YOUR CARD", team="OUR TEAM'S RULES", person="OUR CUSTOMER (not a real person)", base="ALWAYS\n- If you don't know, don't make it up. Write \"needs checking\".\n- Use easy English.\n- Do only your job on the card, not the whole mission.\n- If I paste a teammate's result, use it.\n- At the end, show one thing that a person must check.", go="Start your job now.", chk="ALWAYS\n- Don't rewrite anything. Only tell me what is wrong.\n- Use easy English.\n\nSay \"Ready. Paste the result.\" and wait for me.", plain="Our team has this mission. Please do it.")),
"ko": dict( pickAB="A나 B를 먼저 누르세요", more300="300명 중 한 명 더 뽑기", cpa="기록 읽는 에이전트 복사", nc="새 대화", pa="붙여 넣기", home="처음", start="시작", next="다음", back="이전", close="닫기", again="에이전트에 규칙 더하기", harp="방금 하나를 만드셨습니다.",
 job=dict(A0="확인할 법을 찾습니다.", A1="손님의 하룻밤을 짭니다.", A2="틀린 곳만 찾고 고치지 않습니다.", B0="왜 다시 안 오는지 짐작해 봅니다.", B1="30일 계획과 메시지를 씁니다.", B2="틀린 곳만 찾고 고치지 않습니다."),title="나만의 AI 에이전트 만들기", sub="챗GPT처럼 쓰던 AI 대화창이면 됩니다.", how="복사를 누르고, 새 대화를 열고, 붙여 넣으면 됩니다.",
 teen="청소년은 새로 가입하지 않고 대학생 화면으로 함께 합니다.",
 w="진짜 건물 기록 읽기", wp="지금 우리가 있는 동해시 청소년센터를 찾아봅니다.",
 w1="기록을 엽니다", wb="기록 열기", w2="그 화면의 글을 복사하거나 화면을 찍습니다.", w3="새 대화에 붙여 넣고, 기록 글이나 화면 사진을 더합니다.", w4="숫자 하나를 직접 맞춰 봅니다.",
 wt="""너는 AI 에이전트야. 이름은 "기록 읽는 에이전트". 맡은 일은 하나야.

[너의 카드]
할 일: 내가 주는 토지·건축물 기록을 읽고 쉬운 한국어로 설명한다.
- 표로 만든다: 항목, 기록에 적힌 값, 무슨 뜻인지.
- 주소, 용도, 층수, 연면적, 사용승인일을 넣는다.
- 내가 준 기록만 쓴다. 없는 것은 "기록에 없음"이라고 쓴다.
- 이 기록만으로 알 수 없는 것 세 가지를 쓴다.
멈추고 사람에게 묻기: 건물이 합법이다, 안전하다, 써도 된다고 말하지 않는다. 누구에게 물어볼지 말한다.

"준비됐어요. 기록을 주세요."라고 말하고 기다려.""",
 more="다음에는 학교나 시청을 찾아보세요. 친구 집은 찾지 않습니다.", lawA="A목장은 내용을 바꾼 이야기라 사이트에서 찾을 수 없습니다. 대신 방금 배운 것을 쓰세요. 건물 기록에는 그 건물을 무엇으로 쓸 수 있는지가 적혀 있습니다.",
 s1="미션 고르기", s1p="1~5팀은 A, 6~10팀은 B", read="미션 읽기", person="손님 한 명 고르기", personp="컴퓨터가 만든 인물이고 실제 사람이 아닙니다.", nop="아직 안 고름",
 s2="먼저 에이전트 없이 묻기", s2p="이 답을 남겨 두세요. 나중에 비교합니다.",
 s3="이제 에이전트에게", s3p="에이전트마다 일 하나, 새 대화 하나.",
 mine="우리 팀 규칙", ph=["예: 쉬운 말로 써 줘. 표는 짧게.", "예: 한 사람이 할 수 있는 일만 넣어 줘."],
 s4="새 대화에서 검사하기", s4p="검사하는 에이전트를 먼저 붙이고, 그다음 결과를 붙여 넣습니다.", ph3="예: 숫자는 하나씩 다시 확인해 줘.",
 s5="규칙 한 줄 더하고 다시", s5p="AI가 무엇을 틀렸나요? 다시 틀리지 않게 규칙을 만듭니다.", mistake="AI가 한 실수 하나", mph="발표 때 말합니다.",
 har=["규칙","검사","사람의 승인","= 하네스"],
 s6="한 장으로 보여 주기", s6p="캔바나 종이에 만들고 2분 동안 말합니다.",
 four=["무엇을, 왜 만들었나","AI가 한 일, 우리가 한 일","AI가 틀린 것","“우리는 이름을 겁니다. 왜냐하면 …”"],
 copy="복사", done="복사했습니다. 새 대화에 붙여 넣으세요.", fail="아래 글을 직접 선택해 복사해 주세요.", see="글 보기", open="대화창 열기", safety="실명, 전화번호, 비밀번호는 넣지 않습니다.", agent="에이전트", saved="적은 글은 이 브라우저에만 남습니다.",
 p=dict(you="너는 우리 팀의 AI 에이전트야. 이름은", one="맡은 일은 하나야.", facts="미션", rules="너의 카드", team="우리 팀 규칙", person="우리 손님 (실제 사람이 아님)", base="늘 지킬 것\n- 모르면 지어내지 말고 \"확인 필요\"라고 써.\n- 쉬운 한국어로 써.\n- 미션 전체가 아니라 카드에 적힌 너의 일만 해.\n- 내가 팀원의 결과를 붙여 넣으면 그것을 써.\n- 마지막에 사람이 꼭 확인할 것 하나를 알려 줘.", go="이제 맡은 일을 시작해.", chk="늘 지킬 것\n- 고쳐 쓰지 말고 틀린 곳만 알려 줘.\n- 쉬운 한국어로 써.\n\n\"준비됐어요. 결과를 붙여 넣어 주세요.\"라고 말하고 기다려.", plain="우리 팀 미션이야. 해 줘."))}

HTML = r'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Make your own AI agents</title>
<style>__FONT__
:root{--a1:#2C6349;--a2:#43825E;--a3:#6FA98B;--a4:#A2CCB6;--a5:#D0E5D9;--b1:#43843A;--b2:#63A94F;--b3:#8FCB77;--b4:#BEE0AA;--b5:#E4F2D8;--c1:#2A6A7A;--c2:#3C8B9C;--c3:#6FB6C4;--c4:#ABD7E0;--c5:#DCEDF1;--paper:#F7F2E6;--ink:#20362B;--rule:#DAD8C6;--red:#A8402F}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:19px/1.5 P,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;word-break:keep-all;overflow-wrap:anywhere}
button,a.btn{font:inherit;font-weight:700;color:var(--a1);background:none;border:0;cursor:pointer;text-decoration:none}:focus-visible{outline:4px solid var(--b2);outline-offset:3px}
header{position:fixed;inset:0 0 auto;z-index:5;background:var(--paper);height:74px;display:flex;align-items:center;gap:14px;padding:0 22px;border-bottom:1px solid var(--rule)}
.path{flex:1;display:flex;align-items:center;max-width:760px;margin:auto}.path button{width:46px;height:46px;flex:none;border-radius:50%;background:#fff;border:2px solid var(--a4);padding:7px;display:grid}.path svg{width:100%;height:100%}
.path i{flex:1;height:3px;background:var(--a5)}.path .did{background:var(--b4);border-color:var(--b2)}.path i.did{background:var(--b2)}.path .now{border:3px solid var(--a1);transform:scale(1.16);background:#fff}
.lang{border:2px solid var(--a1)!important;border-radius:10px;min-height:44px;padding:0 13px}
main{padding:74px 0 88px;min-height:100vh;display:grid}.step{display:grid;grid-template-columns:44% 1fr;min-height:calc(100vh - 162px)}.art{position:relative;display:grid;place-items:center;overflow:hidden;min-height:280px}.art>svg{width:100%;height:100%;display:block}
.say{padding:44px min(6vw,76px);align-self:center;max-width:820px}.wide{padding:40px 24px;max-width:1120px;margin:auto;width:100%}
h1,h2{font-family:P;font-weight:700;letter-spacing:-.025em;line-height:1.12;color:var(--a1);margin:0 0 16px}h1{font-size:clamp(40px,5.4vw,76px)}h2{font-size:clamp(34px,3.9vw,54px)}.lead{font-size:22px;margin:0 0 26px}
.trio{display:flex;align-items:center;gap:10px;margin:30px 0}.trio div{flex:1;max-width:150px;text-align:center;font-weight:700}.trio svg{width:84px;height:84px;display:block;margin:0 auto 8px}.trio>b{font-size:30px;color:var(--b2)}
.big{display:inline-flex;align-items:center;justify-content:center;gap:12px;background:var(--a1)!important;color:#fff!important;border-radius:16px;min-height:62px;padding:12px 28px;font-size:22px!important}.big svg{width:30px;height:30px;flex:none}.big.lite{background:var(--b4)!important;color:var(--a1)!important}
.do{list-style:none;margin:0;padding:0;display:grid;gap:16px}.do li{display:grid;grid-template-columns:54px 1fr;gap:16px;align-items:center;font-size:21px;font-weight:700}.do li>i{font-style:normal;width:54px;height:54px;border-radius:50%;background:var(--b4);color:var(--a1);display:grid;place-items:center;font-size:26px}
.small{font-size:16px;margin:22px 0 0;color:#42584B}details{margin-top:12px}summary{cursor:pointer;font-weight:700;color:var(--a2);font-size:16px;padding:8px 0}pre{white-space:pre-wrap;font:16px/1.6 P,"Apple SD Gothic Neo",sans-serif;background:#fff;border-radius:12px;padding:16px;margin:4px 0 0;max-height:340px;overflow:auto;text-align:left}
.pick{display:grid;grid-template-columns:1fr 1fr;gap:22px}.pick button{padding:0;border-radius:24px;overflow:hidden;background:#fff;text-align:left;border:5px solid transparent;position:relative}.pick button[aria-pressed=true]{border-color:var(--b2)}.pick .pic{height:min(30vh,300px);display:block;width:100%;object-fit:cover}.pick span{display:block;padding:16px 22px 20px;font-size:27px;line-height:1.25}.pick em{font-style:normal;position:absolute;left:18px;top:18px;width:58px;height:58px;border-radius:50%;background:var(--paper);display:grid;place-items:center;font-size:30px}
.nudge button{border-color:var(--red)!important;animation:nd .5s}@keyframes nd{25%{transform:translateX(-9px)}75%{transform:translateX(9px)}}@media(prefers-reduced-motion:reduce){.nudge button{animation:none}}.ask{font-size:23px;font-weight:700;margin:24px 0 0}.ppl{display:grid;grid-template-columns:repeat(10,1fr);gap:8px;margin:14px 0}.ppl button{padding:8px 2px;border-radius:16px;font-size:15px;line-height:1.25;border:3px solid transparent}.ppl button[aria-pressed=true]{background:#fff;border-color:var(--b2)}.ppl svg{width:100%;max-width:84px;display:block;margin:0 auto 4px}
.who{display:grid;grid-template-columns:auto 1fr;gap:18px;background:#fff;border-radius:20px;padding:20px;font-size:17px;white-space:pre-line}.who svg{width:96px}
.ags{display:grid;grid-template-columns:1fr 1fr;gap:24px}.ag{background:#fff;border-radius:26px;overflow:hidden;display:flex;flex-direction:column}.ag .pf{height:min(26vh,250px);display:grid;place-items:end center;position:relative}.ag .pf{overflow:hidden}.ag .pf img{position:absolute;bottom:0;left:50%;transform:translateX(-50%);height:100%;display:block}.ag .pf b{z-index:1;position:absolute;left:18px;top:14px;font-size:30px;width:54px;height:54px;border-radius:50%;background:var(--paper);color:var(--a1);display:grid;place-items:center}.ag .tx{padding:20px 24px 22px}.ag h3{font-size:29px;line-height:1.2;margin:0 0 4px;color:var(--a1)}.ag p{margin:0 0 14px}
label{display:block;font-weight:700;font-size:16px;margin:0 0 6px;color:var(--a2)}textarea{width:100%;font:inherit;color:inherit;border:2px dashed var(--a3);border-radius:14px;background:var(--paper);padding:10px 14px;min-height:76px;resize:vertical;margin-bottom:12px}.ag .big{width:100%}
.four{display:grid;grid-template-columns:1fr 1fr;gap:16px}.four div{background:#fff;border-radius:20px;padding:20px;font-size:21px;font-weight:700;line-height:1.35}.four svg{width:62px;height:62px;display:block;margin-bottom:10px}
.har{display:flex;align-items:center;gap:12px;margin:22px 0 0;font-size:20px;font-weight:700;flex-wrap:wrap}.har span{background:var(--b4);border-radius:12px;padding:8px 16px}.har span:last-child{background:var(--a1);color:#fff}
nav{position:fixed;inset:auto 0 0;z-index:5;height:88px;background:var(--paper);border-top:1px solid var(--rule);display:flex;justify-content:space-between;align-items:center;padding:0 24px}nav .back{min-height:54px;padding:0 18px;font-size:20px}nav .big[disabled]{background:var(--rule)!important;color:#5B6A60!important;cursor:default}
#toast{position:fixed;z-index:9;left:50%;bottom:104px;transform:translateX(-50%);background:var(--ink);color:#fff;border-radius:20px;padding:18px 22px;width:min(560px,calc(100vw - 28px));font-weight:700;font-size:20px}#toast[hidden]{display:none}#toast div{display:flex;gap:8px;margin-top:12px}#toast a{flex:1;text-align:center;background:var(--b4);color:var(--a1);border-radius:12px;padding:12px 4px;text-decoration:none}#toast button{position:absolute;right:8px;top:6px;color:#fff;font-size:26px;width:44px;height:44px}
@media(max-width:820px){main{align-content:start}.step{grid-template-columns:1fr;min-height:0}.art{height:32vh;min-height:220px}.say{padding:26px 20px 34px;align-self:start}.wide{padding:26px 16px}.pick,.ags{grid-template-columns:1fr}.pick .pic{height:21vh}.ppl{grid-template-columns:repeat(5,1fr)}.ag .pf{height:230px}header{padding:0 10px;gap:8px}.path button{width:34px;height:34px;padding:4px}.path i{min-width:3px}.lang{padding:0 8px;font-size:15px}.trio svg{width:66px;height:66px}.big{width:100%;font-size:20px!important}nav .big{width:auto}.har{font-size:18px}.four div{font-size:18px;padding:16px}}
</style></head><body>__SPRITE__
<header><div class="path" id="path"></div><button class="lang" id="lang"></button></header><main id="m"></main><nav id="nav"></nav><div id="toast" role="status" hidden></div>
<script>
const X=__X__,D=__D__,T=__T__,F="../assets/",$=s=>document.querySelector(s);
let st={l:"en",m:"",c:"",r:{},x:"",s:0};try{Object.assign(st,JSON.parse(localStorage.woosong2||"{}"))}catch(e){}
const q=new URLSearchParams(location.search);if(q.get("m"))st.m=q.get("m").toUpperCase()=="B"?"B":"A";if(q.get("l"))st.l=q.get("l")=="ko"?"ko":"en";if(q.get("s"))st.s=Math.min(7,+q.get("s")||0);if(q.get("c"))st.c=isNaN(q.get("c"))?q.get("c"):+q.get("c");
const save=()=>{try{localStorage.woosong2=JSON.stringify(st)}catch(e){}},esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c])),key=i=>st.m+i;
const land=()=>`https://land.hay.coffee/?pnu=5117010100103610001&lang=${st.l}`;
const isX=c=>String(c)[0]=="x";
function person(c){if(!isX(c))return D.people[st.l][c].text;const x=X[+String(c).slice(1)],k=st.l=="ko";if(!x)return "";
 return k?`${x[0]}번 · ${x[1]=="man"?"남":"여"} · ${x[2]}세 · ${x[4]}\n\n- 함께 사는 사람: ${x[6]}\n- 하는 일: ${x[7]}\n- 주말: ${x[9]}\n- 음식: ${x[10]}`:`No. ${x[0]} · ${x[1]} · ${x[2]} · ${x[3]}\n\n- Lives with: ${x[5]}\n- Interest: ${x[8]}\n- Job (Korean): ${x[7]}\n- Weekend (Korean): ${x[9]}\n- Food (Korean): ${x[10]}`}
function prompt(i){if(i==9)return T[st.l].wt;const t=T[st.l].p,M=D[st.l][st.m],who=st.m=="B"&&st.c!==""?`\n\n[${t.person}]\n${person(st.c)}`:"",f=`[${t.facts}: ${M.title}]\n${M.brief}${who}`;
 if(i<0)return `${t.plain}\n\n${f}`;const c=M.cards[i],r=(st.r[key(i)]||"").trim();
 return `${t.you} "${c.name}". ${t.one}\n\n[${t.rules}]\n${c.text}${r?`\n\n[${t.team}]\n${r}`:""}\n\n${f}\n\n${i==2?t.chk:t.base+"\n\n"+t.go}`}
// ---- 그림
const u=(n,x,y,w)=>`<use href="#f-${n}" x="${x}" y="${y}" width="${w}" height="${w}"/>`,svg=(w,h,b,c="")=>`<svg viewBox="0 0 ${w} ${h}" ${c} aria-hidden="true">${b}</svg>`,sl='preserveAspectRatio="xMidYMid slice"';
const I={cp:svg(64,64,'<rect x="8" y="8" width="34" height="42" rx="6" fill="#6FA98B"/><rect x="20" y="16" width="36" height="42" rx="6" fill="#fff"/><path d="M28 28h20M28 37h20M28 46h12" stroke="#2C6349" stroke-width="4" stroke-linecap="round"/>'),
 copy:svg(64,64,'<rect x="8" y="8" width="34" height="42" rx="6" fill="#A2CCB6"/><rect x="20" y="16" width="36" height="42" rx="6" fill="#2C6349"/><path d="M28 28h20M28 37h20M28 46h12" stroke="#BEE0AA" stroke-width="4" stroke-linecap="round"/>'),
 chat:svg(64,64,'<path d="M6 14a8 8 0 0 1 8-8h36a8 8 0 0 1 8 8v24a8 8 0 0 1-8 8H28L14 58V46a8 8 0 0 1-8-8z" fill="#3C8B9C"/><path d="M32 16v20M22 26h20" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'),
 paste:svg(64,64,'<rect x="8" y="10" width="48" height="48" rx="7" fill="#63A94F"/><rect x="20" y="4" width="24" height="13" rx="5" fill="#2C6349"/><path d="M32 24v22m-10-9 10 10 10-10" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'),
 map:svg(64,64,'<path d="M5 14l18-7 18 7 18-7v43l-18 7-18-7-18 7z" fill="#A2CCB6"/><path d="M23 7v43M41 14v43" stroke="#fff" stroke-width="2.5"/><path d="M14 30l16-10 18 5 2 15-20 6-14-3z" fill="none" stroke="#A8402F" stroke-width="4" stroke-linejoin="round"/>'),
 look:svg(64,64,'<circle cx="27" cy="27" r="18" fill="#DCEDF1" stroke="#2C6349" stroke-width="6"/><path d="M41 41l16 16" stroke="#2C6349" stroke-width="9" stroke-linecap="round"/><path d="M19 27l6 7 11-14" fill="none" stroke="#63A94F" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'),
 flag:svg(64,64,'<path d="M14 60V6" stroke="#2C6349" stroke-width="6" stroke-linecap="round"/><path d="M17 8h38l-9 13 9 13H17z" fill="#63A94F"/>'),
 team:svg(64,64,'<circle cx="20" cy="22" r="10" fill="#2C6349"/><path d="M4 56a16 16 0 0 1 32 0z" fill="#2C6349"/><circle cx="44" cy="22" r="10" fill="#63A94F"/><path d="M28 56a16 16 0 0 1 32 0z" fill="#63A94F"/>'),
 plus:svg(64,64,'<rect x="9" y="5" width="46" height="54" rx="7" fill="#BEE0AA"/><path d="M18 18h28M18 28h28" stroke="#43825E" stroke-width="4" stroke-linecap="round"/><path d="M32 36v16M24 44h16" stroke="#A8402F" stroke-width="6" stroke-linecap="round"/>'),
 page:svg(64,64,'<rect x="4" y="11" width="56" height="42" rx="6" fill="#3C8B9C"/><rect x="11" y="18" width="19" height="12" rx="2" fill="#fff"/><rect x="34" y="18" width="19" height="12" rx="2" fill="#BEE0AA"/><rect x="11" y="34" width="19" height="12" rx="2" fill="#BEE0AA"/><rect x="34" y="34" width="19" height="12" rx="2" fill="#fff"/>'),
 oops:svg(64,64,'<path d="M32 5l28 51H4z" fill="#A8402F"/><path d="M32 23v15" stroke="#fff" stroke-width="6" stroke-linecap="round"/><circle cx="32" cy="47" r="3.6" fill="#fff"/>'),
 pen:svg(64,64,'<path d="M8 56l4-15L42 11l11 11-30 30z" fill="#63A94F"/><path d="M42 11l5-5a5 5 0 0 1 7 0l4 4a5 5 0 0 1 0 7l-5 5z" fill="#2C6349"/><path d="M8 56l4-15 11 11z" fill="#F7F2E6"/>')};
const tree=(x,y,s,c="#2C6349")=>`<path d="M${x} ${y}l${-26*s} ${56*s}h${18*s}l${-24*s} ${46*s}h${64*s}l${-24*s} ${-46*s}h${18*s}z" fill="${c}"/>`,sheep=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M12 26v14M34 26v14" stroke="#20362B" stroke-width="5"/><g fill="#E6D3AE"><circle cx="12" cy="18" r="12"/><circle cx="24" cy="13" r="13"/><circle cx="36" cy="18" r="12"/></g><ellipse cx="50" cy="16" rx="8" ry="10" fill="#20362B"/></g>`;
const hut=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M4 112h196v20H4z" fill="#8A4B22"/><path d="M78 112V66q4-18 22-20h62q20 2 24 22l4 44z" fill="#D9772B"/><path d="M78 112V66q4-18 22-20h10q-14 8-14 26v40z" fill="#B85F1F"/><rect x="126" y="66" width="34" height="26" rx="3" fill="#20262B"/><path d="M130 70h12v18h-12zM145 70h11v18h-11z" fill="#FFE08A"/><g fill="#A8622C"><path d="M10 44h8v70h-8zM62 44h8v74h-8zM192 44h8v70h-8z"/><path d="M8 84h60v6H8z"/><path d="M20 88h4v24h-4zM31 88h4v24h-4zM42 88h4v24h-4zM53 88h4v24h-4z"/></g><path d="M166 24V4q-7-7 0-14h-3v-6h18v6h-3q7 7 0 14v20z" fill="#2B2420"/><path d="M-14 42L66 8q12-4 26 0l128 34-2 10-146 6z" fill="#2B2420"/><path d="M-12 38L66 2q12-5 26 0l126 34q4 5-4 7L74 50z" fill="#fff"/><path d="M74 50L80 0q6-1 12 2l126 34q4 5-4 7z" fill="#E3EDF3"/></g>`;
const A={night:c=>svg(600,400,`<path d="M0 0h600v400H0z" fill="#24506B"/><circle cx="506" cy="62" r="30" fill="#FFE9A8"/><g fill="#fff"><circle cx="110" cy="46" r="3"/><circle cx="214" cy="30" r="2.6"/><circle cx="330" cy="54" r="3"/><circle cx="420" cy="28" r="2.6"/></g><path d="M0 210L96 130l70 52 110-96 92 78 66-44 166 108v162H0z" fill="#5F8AA3"/><path d="M276 86l92 78-34-8-28 12-26-20-34 16-30-12zM96 130l70 52-30-6-24 10-22-14-40 6zM434 120l74 48-32-2-26 8-20-14-30 2z" fill="#EAF2F6"/><path d="M0 236q150-50 300-14t300-18v196H0z" fill="#3F6C5B"/><path d="M0 286q160-44 320-10t280-14v138H0z" fill="#F2F6F8"/>${tree(30,176,.95)}${tree(566,172,1)}${tree(300,186,.6)}${hut(68,216,.46)}${hut(196,226,.46)}${hut(462,216,.46)}${hut(264,246,.92)}${sheep(60,338,.9)}${sheep(142,354,1)}${sheep(506,346,.9)}`,`class="${c||""}" preserveAspectRatio="xMidYMax slice"`),
 map:()=>svg(600,700,`<path d="M0 0h600v700H0z" fill="#6FA98B"/><g fill="none" stroke="#A2CCB6" stroke-width="5"><path d="M-20 160Q160 60 300 130T640 60M-20 250Q170 150 310 220T640 150M-20 610Q190 500 330 590T640 520M-20 690Q190 590 340 670T640 600"/></g><path d="M470-20l-60 280 80 460" fill="none" stroke="#F7F2E6" stroke-width="34"/><path d="M110 300l150-60 150 34 10 170-130 62-170-26z" fill="#BEE0AA" stroke="#A8402F" stroke-width="13" stroke-linejoin="round"/>${u("102",190,284,160)}${tree(70,70,.9)}${tree(140,90,.7,"#43825E")}${tree(540,360,.9)}${tree(60,520,.8)}<g transform="translate(330 480) scale(3.1)"><circle cx="27" cy="27" r="20" fill="#DCEDF1" fill-opacity=".75" stroke="#20362B" stroke-width="5"/><path d="M42 42l17 17" stroke="#20362B" stroke-width="9" stroke-linecap="round"/><path d="M17 22h20M17 31h13" stroke="#2C6349" stroke-width="4" stroke-linecap="round"/></g>`,sl),
 talk:()=>svg(600,700,`<path d="M0 0h600v700H0z" fill="#ABD7E0"/><path d="M90 130a34 34 0 0 1 34-34h300a34 34 0 0 1 34 34v120a34 34 0 0 1-34 34H210l-74 60v-60h-12a34 34 0 0 1-34-34z" fill="#fff"/><path d="M150 160h240M150 215h150" stroke="#3C8B9C" stroke-width="20" stroke-linecap="round"/><path d="M510 430a34 34 0 0 0-34-34H196a34 34 0 0 0-34 34v130a34 34 0 0 0 34 34h190l74 60v-60h16a34 34 0 0 0 34-34z" fill="#2A6A7A"/><text x="336" y="556" text-anchor="middle" font-size="170" font-weight="700" fill="#fff" font-family="P,sans-serif">?</text>`,sl),
 loop:()=>svg(600,700,`<path d="M0 0h600v700H0z" fill="#BEE0AA"/><g fill="none" stroke="#2C6349" stroke-width="20" stroke-linecap="round"><path d="M392 150Q486 230 486 378m-34-34 34 36 34-36M400 540Q300 606 208 540m8 46-10-48 48-6M112 406Q112 240 196 158m-46 0 48-6-4 48" stroke-linejoin="round"/></g><g transform="translate(228 60)"><rect width="144" height="144" rx="26" fill="#fff"/><svg x="22" y="22" width="100" height="100" viewBox="0 0 64 64">${I.chat}</svg></g><g transform="translate(410 420)"><rect width="144" height="144" rx="26" fill="#fff"/><svg x="22" y="20" width="100" height="100" viewBox="0 0 64 64">${I.oops}</svg></g><g transform="translate(46 420)"><rect width="144" height="144" rx="26" fill="#fff"/><svg x="22" y="22" width="100" height="100" viewBox="0 0 64 64">${I.plus}</svg></g>`,sl),
 slide:()=>svg(600,700,`<path d="M0 0h600v700H0z" fill="#3C8B9C"/><path d="M300 500v130M190 660l110-90 110 90" stroke="#20362B" stroke-width="18" stroke-linecap="round" fill="none"/><rect x="60" y="150" width="480" height="350" rx="26" fill="#F7F2E6"/><rect x="92" y="182" width="200" height="130" rx="14" fill="#BEE0AA"/><rect x="308" y="182" width="200" height="130" rx="14" fill="#A2CCB6"/><rect x="92" y="328" width="200" height="140" rx="14" fill="#F3D5CE"/><rect x="308" y="328" width="200" height="140" rx="14" fill="#2C6349"/><svg x="152" y="207" width="80" height="80" viewBox="0 0 64 64">${I.flag}</svg><svg x="368" y="207" width="80" height="80" viewBox="0 0 64 64">${I.team}</svg><svg x="152" y="356" width="80" height="80" viewBox="0 0 64 64">${I.oops}</svg><svg x="368" y="358" width="80" height="80" viewBox="0 0 64 64">${I.pen}</svg>`,sl)};
const HC=["#3A2A22","#5A3B28","#20242C","#6B4630","#3A2A22","#8A5A3B","#54494A","#6E6664","#20242C","#3A2A22"],SC=["#A8402F","#3C8B9C","#63A94F","#D08A2E","#2C6349","#7A5C93","#2A6A7A","#B4606F","#43825E","#3B5D8F"],BG=["#F3D5CE","#DCEDF1","#E4F2D8","#FBE7C2","#D0E5D9","#E6DDF0","#ABD7E0","#F5DCE0","#BEE0AA","#D5DFEF"];
function who(i){let o="";if(isX(i)){const x=X[+String(i).slice(1)];o="Any";i=x[1]=="man"?8+x[0]%2:x[2]>49?6+x[0]%2:x[0]%6}const h=HC[i],m=i>7,long=[1,0,1,0,1,0,0,1][i],od=o||D.people.en[i].text.match(/First order: (\w+)/)[1],it={Milk:22,Grilling:23,Coffee:18}[od]||91;
 return svg(100,100,`<circle cx="50" cy="50" r="50" fill="${BG[i]}"/><clipPath id="k${i}"><circle cx="50" cy="50" r="50"/></clipPath><g clip-path="url(#k${i})">${m?"":`<path d="M27 44a23 25 0 0 1 46 0v${long?32:14}a6 6 0 0 1-6 6H33a6 6 0 0 1-6-6z" fill="${h}"/>`}<path d="M14 104a36 32 0 0 1 72 0z" fill="${SC[i]}"/><path d="M43 58h14v14a7 7 0 0 1-14 0z" fill="#E9B48F"/><ellipse cx="50" cy="45" rx="17" ry="20" fill="#F6C9A6"/><path d="${m?"M31 42q-1-22 19-22t19 22q-5-11-12-12-13 2-19-2-5 5-7 14z":i%2?"M32 42q2-18 18-19 16 1 18 19-12-1-20-10-5 8-16 10z":"M32 44q0-21 18-21t18 21q-4-9-8-11H40q-5 3-8 11z"}" fill="${h}"/><circle cx="43" cy="47" r="2.2" fill="#20362B"/><circle cx="57" cy="47" r="2.2" fill="#20362B"/><path d="M44 55q6 5 12 0" stroke="#20362B" stroke-width="2.2" fill="none" stroke-linecap="round"/>${[1,5].includes(i)?'<g fill="none" stroke="#20362B" stroke-width="1.8"><circle cx="43" cy="47" r="6"/><circle cx="57" cy="47" r="6"/><path d="M49 47h2"/></g>':""}</g><circle cx="82" cy="80" r="17" fill="#fff"/>${u(it,70,68,24)}`)}
const PF={9:["shaphan","#8FA3C0"],A0:["ezra",""],A1:["noah",""],B0:["lydia",""],B1:["baruch",""],A2:["shimei",""],B2:["shimei",""]},BGF=__BGF__;
const img=k=>`<img src="${F}faces/${PF[k][0]}.jpg" alt="">`,copyBtn=(i,c="")=>`<button class="big ${c}" data-c="${i}">${I.cp}${i==9?T[st.l].cpa:T[st.l].copy}</button>`,see=i=>`<details id="d${i}"><summary>${T[st.l].see}</summary><pre id="p${i}">${esc(prompt(i))}</pre></details>`;
function ag(i){const t=T[st.l],c=D[st.l][st.m].cards[i],k=key(i);return `<div class="ag"><div class="pf" style="background:${BGF[PF[k][0]]}"><b>${i+1}</b>${img(k)}</div><div class="tx"><h3>${esc(c.name)}</h3><p>${t.job[k]}</p><label for="r${i}">+ ${t.mine}</label><textarea id="r${i}" data-r="${i}" placeholder="${esc(i==2?t.ph3:t.ph[i])}">${esc(st.r[k]||"")}</textarea>${copyBtn(i)}${see(i)}</div></div>`}
const two=(a,b)=>`<div class="step"><div class="art">${a}</div><div class="say">${b}</div></div>`;
const V=[t=>two(`<div style="background:#2C6349;width:100%;height:100%;display:grid;grid-template:repeat(2,minmax(0,1fr))/repeat(2,minmax(0,1fr));position:absolute;inset:0">${["lydia","shimei","baruch","noah"].map(f=>`<div style="background:${BGF[f]};display:grid;place-items:end center;overflow:hidden;min-height:0"><img src="${F}faces/${f}.jpg" alt="" style="width:100%;height:100%;min-height:0;object-fit:contain;object-position:bottom"></div>`).join("")}</div>`,`<h1>${t.title}</h1><div class="trio"><div>${I.copy}${t.copy}</div><b>→</b><div>${I.chat}${t.nc}</div><b>→</b><div>${I.paste}${t.pa}</div></div><p class="lead">${t.sub}</p><p class="small">${t.teen}<br>${t.safety}</p>`),
 t=>two(A.map(),`<h2>${t.w}</h2><p class="lead">${t.wp}</p><ol class="do"><li><i>1</i><span><a class="btn big lite" target="_blank" rel="noopener" href="${land()}">${I.map}${t.wb}</a></span></li><li><i style="overflow:hidden;background:${BGF.shaphan}"><img src="${F}faces/shaphan.jpg" alt="" style="width:100%"></i><span>${copyBtn(9)}</span></li><li><i>2</i><span>${t.w3}</span></li><li><i>3</i><span>${t.w4}</span></li></ol>${see(9)}<p class="small">${t.more}</p>`),
 t=>`<div class="wide"><h2>${t.s1}</h2><div class="pick"><button data-m="A" aria-pressed="${st.m=="A"}"><em>A</em>${A.night("pic")}<span>${esc(D[st.l].A.title)}</span></button><button data-m="B" aria-pressed="${st.m=="B"}"><em>B</em><img class="pic" src="${F}photo/prod.jpg" alt="" style="object-position:50% 62%"><span>${esc(D[st.l].B.title)}</span></button></div>${st.m?`<p class="ask">${esc(D[st.l][st.m].ask)}</p><details><summary>${t.read}</summary><pre>${esc(D[st.l][st.m].brief)}</pre></details>`:`<p class="ask">${t.s1p}</p>`}${st.m=="B"?`<p class="ask">${t.person}</p><div class="ppl">${D.people[st.l].map((p,i)=>`<button data-p="${i}" aria-pressed="${String(st.c)===String(i)}">${who(i)}${esc(p.name.split(" · ")[0])}<br>${esc(p.name.split(" · ")[1])}</button>`).join("")}</div><button class="big lite" data-x="1">${I.team}${t.more300}</button>${st.c!==""?`<div class="who" style="margin-top:16px">${who(st.c)}<div>${esc(person(st.c))}</div></div>`:""}<p class="small">${t.personp} NVIDIA Nemotron-Personas-Korea (CC BY 4.0)</p>`:""}</div>`,
 t=>two(A.talk(),`<h2>${t.s2}</h2><p class="lead">${t.s2p}</p>${copyBtn(-1)}${see(-1)}`),
 t=>`<div class="wide"><h2>${t.s3}</h2><p class="lead">${t.s3p}</p><div class="ags">${ag(0)}${ag(1)}</div></div>`,
 t=>`<div class="wide"><h2>${t.s4}</h2><div class="ags" style="align-items:center"><div>${svg(520,300,`<g transform="translate(10 60)"><rect width="190" height="180" rx="26" fill="#A2CCB6"/><path d="M34 46h120M34 82h120M34 118h80" stroke="#2C6349" stroke-width="13" stroke-linecap="round"/></g><path d="M222 150h62m-24-26 28 26-28 26" stroke="#A8402F" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/><g transform="translate(316 60)"><rect width="190" height="180" rx="26" fill="#3C8B9C"/><svg x="45" y="38" width="104" height="104" viewBox="0 0 64 64">${I.look}</svg></g>`)}<p class="ask" style="margin-top:0">${t.s4p}</p></div>${ag(2)}</div></div>`,
 t=>two(A.loop(),`<h2>${t.s5}</h2><p class="lead">${t.s5p}</p><label for="x">${t.mistake}</label><textarea id="x" placeholder="${esc(t.mph)}">${esc(st.x)}</textarea><button class="big lite" data-g="4">${I.plus}${t.again}</button><p class="har">${t.har.map(x=>`<span>${x}</span>`).join("")}</p><p class="small">${t.harp}</p>`),
 t=>two(A.slide(),`<h2>${t.s6}</h2><p class="lead">${t.s6p}</p><div class="four">${t.four.map((x,i)=>`<div>${[I.flag,I.team,I.oops,I.pen][i]}${esc(x)}</div>`).join("")}</div>`)];
const IC=[svg(64,64,'<path d="M8 32L32 10l24 22v24H38V40H26v16H8z" fill="#2C6349"/>'),I.map,I.flag,I.chat,I.team,I.look,I.plus,I.page];
function draw(top){if(st.s>2&&!st.m)st.s=2;const t=T[st.l];document.documentElement.lang=st.l;document.title=t.title;$("#lang").textContent=st.l=="en"?"한국어":"EN";
 $("#path").innerHTML=IC.map((x,i)=>(i?`<i class="${i<=st.s?"did":""}"></i>`:"")+`<button data-g="${i}" aria-label="${esc([t.home,t.w,t.s1,t.s2,t.s3,t.s4,t.s5,t.s6][i])}" ${i==st.s?'aria-current="step"':""} class="${i==st.s?"now":i<st.s?"did":""}">${x}</button>`).join("");
 $("#m").innerHTML=V[st.s](t);const stop=st.s==2&&!st.m;$("#nav").innerHTML=(st.s?`<button class="back" data-g="${st.s-1}">← ${t.back}</button>`:"<span></span>")+(st.s<7?`<button class="big" data-g="${st.s+1}">${stop?t.pickAB:(st.s?t.next:t.start)+" →"}</button>`:"");if(top)scrollTo(0,0);save()}
async function copy(s){try{await navigator.clipboard.writeText(s);return true}catch(e){const a=document.createElement("textarea");a.value=s;a.style.cssText="position:fixed;top:0;opacity:0";document.body.append(a);a.select();let ok=false;try{ok=document.execCommand("copy")}catch(e){}a.remove();return ok}}
let tm;function toast(ok){const t=T[st.l],x=$("#toast");x.innerHTML=`${ok?t.done:t.fail}<button aria-label="${t.close}" data-z="1">×</button>${ok?'<div><a target="_blank" rel="noopener" href="https://chatgpt.com/">ChatGPT</a><a target="_blank" rel="noopener" href="https://gemini.google.com/">Gemini</a><a target="_blank" rel="noopener" href="https://claude.ai/">Claude</a></div>':""}`;x.hidden=false;clearTimeout(tm);tm=setTimeout(()=>x.hidden=true,12000)}
document.addEventListener("click",async e=>{const b=e.target.closest("button");if(!b||b.disabled)return;const d=b.dataset;if(b.id=="lang"){st.l=st.l=="en"?"ko":"en";draw()}else if(d.z)$("#toast").hidden=true;else if(d.g){if(+d.g>2&&!st.m){st.s=2;draw();const k=$(".pick");k.scrollIntoView({block:"center"});k.classList.remove("nudge");void k.offsetWidth;k.classList.add("nudge");return}st.s=+d.g;$("#toast").hidden=true;draw(1)}else if(d.m){st.m=d.m;draw()}else if(d.p){st.c=+d.p;draw()}else if(d.x){st.c="x"+Math.floor(Math.random()*X.length);draw()}else if(d.c){const ok=await copy(prompt(+d.c));toast(ok);if(!ok)$("#d"+d.c).open=true}});
document.addEventListener("input",e=>{const x=e.target;if(x.dataset.r){st.r[key(+x.dataset.r)]=x.value;$("#p"+x.dataset.r).textContent=prompt(+x.dataset.r)}if(x.id=="x")st.x=x.value;save()});
draw();
</script></body></html>'''
import subprocess
def edge(name):  # 캐릭터 그림의 바탕색을 왼쪽 위 점에서 읽는다
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(R / f"assets/faces/{name}.jpg"), "-vf", "crop=6:6:2:2,scale=1:1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return "#%02X%02X%02X" % tuple(b[:3])
BGF = {n: edge(n) for n in ("shaphan", "ezra", "noah", "lydia", "baruch", "shimei")}
IDX = (R / "index.html").read_text()
syms = {}
for m in re.finditer(r'<symbol id="(f-\d+)"[\s\S]*?</symbol>', IDX): syms.setdefault(m[1], m[0])
import csv
X300 = []
for row in list(csv.reader((P / "mission-b/customers-300.csv").open(encoding="utf-8-sig")))[1:]:
    X300.append([int(row[0]), row[1], int(row[2]), *row[3:]])
assert len(X300) == 300 and all(len(x) == 11 for x in X300)
SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + "".join(syms[f"f-{n}"] for n in ("18", "22", "23", "91", "102")) + "</svg>"
FONT = '@font-face{font-family:P;src:url(../fonts/pretendard-regular.woff2) format("woff2");font-weight:400;font-display:swap}@font-face{font-family:P;src:url(../fonts/pretendard-bold.woff2) format("woff2");font-weight:700;font-display:swap}'
js = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
OUT.write_text(HTML.replace("__FONT__", FONT).replace("__SPRITE__", SPRITE).replace("__BGF__", json.dumps(BGF)).replace("__X__", js(X300)).replace("__D__", js(D)).replace("__T__", js(T)))
print(OUT, OUT.stat().st_size)
