# Tools and GitHub links · 도구와 깃허브 주소

You don't need all of these. Choose one that helps your mission. 다 쓸 필요는 없습니다. 미션에 맞는 것 하나만 고르세요.

Checked on December 19, 2026. Keys and free limits can change, so read each page first.

## Start here · 먼저 쓰는 것

| Tool | What it does | 하는 일 | GitHub |
| --- | --- | --- | --- |
| Our workshop | Guide, missions, folders | 실습 안내서와 미션 폴더 | <https://github.com/moomoogrange/woosong-harness-lecture> |
| Claude Code | AI that works in your folder (paid plan) | 내 폴더에서 일하는 AI (유료) | <https://github.com/anthropics/claude-code> |
| harness | Designs an agent team for your work | 내 일에 맞는 에이전트 팀을 짜 줌 | <https://github.com/revfactory/harness> |
| harness-lab | Four practice labs (Korean) | 혼자 해 보는 실습 네 가지 | <https://github.com/revfactory/harness-lab> |
| harness-100 | Example agent teams | 에이전트 팀 예시 모음 | <https://github.com/revfactory/harness-100> |
| skills | Example skills from Anthropic | 앤트로픽의 스킬 예시 | <https://github.com/anthropics/skills> |

## Korean public data and documents by chrisryugj · 한국 공공자료와 문서 도구

| Tool | What it does | 하는 일 | Key | GitHub |
| --- | --- | --- | --- | --- |
| korean-law-mcp | Finds Korean laws and court cases. **Good for Mission A** | 법령·판례 찾기. **미션 A에 추천** | Not needed to try | <https://github.com/chrisryugj/korean-law-mcp> |
| archhub-mcp | Building register from one address. [Our demo](demo-address.md) | 주소로 건축물대장 찾기. [시연](demo-address.ko.md) | No | <https://github.com/chrisryugj/archhub-mcp> |
| kordoc | Reads and makes Korean documents (HWP, HWPX, PDF) | 한글·PDF 문서를 읽고 만들기 | No | <https://github.com/chrisryugj/kordoc> |
| kordoc-ai | The same, as a desktop app | 문서 변환·요약 데스크톱 앱 | See page | <https://github.com/chrisryugj/kordoc-ai> |
| Docufinder | Finds files by the words inside them | 파일 속 글로 문서 찾기 | No | <https://github.com/chrisryugj/Docufinder> |
| schoolinfo-mcp | School facts: meals, students, plans | 학교알리미: 급식, 학생 수, 평가 계획 | No | <https://github.com/chrisryugj/schoolinfo-mcp> |
| korean-patent-mcp | Patents, trademarks and designs | 특허·상표·디자인 찾기 | Yes (KIPRIS Plus) | <https://github.com/chrisryugj/korean-patent-mcp> |
| korean-dart-mcp | Reports of Korean companies | 기업 공시 찾기 | Yes (OpenDART) | <https://github.com/chrisryugj/korean-dart-mcp> |
| nmsw | Catches AI-sounding Korean | 한국어 AI 말투 잡아내기 | See page | <https://github.com/chrisryugj/nmsw> |
| fable-ish | Makes Claude check before it says "done" | 끝났다고 하기 전에 확인하게 함 | See page | <https://github.com/chrisryugj/fable-ish> |

More: <https://github.com/chrisryugj>

## Connect to Claude Code · 클로드 코드에 연결하기

Type one line in a terminal, in your mission folder. Then start `claude`. 미션 폴더에서 터미널에 한 줄을 입력하고 `claude`를 시작합니다.

Korean law · 법령

```
claude mcp add --transport http korean-law https://mcp.gomdori.app/law
```

Buildings · 건축물대장

```
claude mcp add --transport http archhub https://mcp.gomdori.app/archhub
```

Schools · 학교 정보

```
claude mcp add --transport http schoolinfo https://mcp.gomdori.app/school
```

Korean documents · 한글 문서 (needs Node.js 20 or newer)

```
npx -y kordoc@latest setup
```

These tools were made by other people. Your question goes to their server, so don't send names, phone numbers or private papers. 다른 사람이 만든 도구라서 질문이 그 서버로 갑니다. 이름, 전화번호, 개인 서류는 보내지 마세요.
