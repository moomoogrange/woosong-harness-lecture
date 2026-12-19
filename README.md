# 수고인류의 리더십: AI와 함께 성장하는 리더

- 발표 화면: https://moomoogrange.github.io/woosong-harness-lecture/
- 실습 페이지: https://woosong-agent-lab.vercel.app
- 실습 안내서: https://moomoogrange.github.io/woosong-harness-lecture/practice/

우송대학교 AIEP Global Leaders Nexus Workshop 2026(2026-12-20–21) 첫째 날 2026-12-20(일) 13:00–17:00 동해청소년센터 특강(13:00–13:30)·해커톤 실습(13:30–16:30)·발표 피드백(16:30–17:00) 발표 화면과 학생 실습 자료입니다. 강사 박요셉(무무목장). 청중이 외국인이라 화면·원고·실습 안내서 모두 영어입니다(2026-12-08 바꿈).

- `index.html` 발표 화면 37장 「Where does your effort go?」 (특강 1–19장, 실습 20–37장. 20장 팀 명단의 이름은 저장소에 올리지 않는 teams.local.js에서 읽음)
- `practice/claude-code.md` 클로드 코드로 하는 실습(영어), `claude-code.ko.md` 한국어판, 실습 폴더 `practice/mission-a`·`mission-b`, 내려받기용 `mission-folders.zip`
- `practice/tools.md` 도구와 깃허브 주소 목록, `practice/demo-address.md` 주소 하나로 건축물대장 정리하는 시연(영어, `.ko.md` 한국어)
- 이 저장소의 로컬 정본: `~/Projects/moomoogrange/woosong-harness-lecture`
- `practice/README.md` 학생 실습 안내서(영어), `practice/README.ko.md` 한국어판
- `src/slides_ko.py` 12-08 한국어판 42장 옛 원본(빌드에는 쓰지 않음). 지금 한국어 원고는 `slides.py`의 ko
- `assets/work/` 에이전트 산출물 그림: 도면(moomoo-facility-architecture 영어 도면 데이터 `lib/drawings/en-*.json`에서 그림), 3D 렌더(`report/web/photo`), 크림 분리기(`public/dairy/separator`), 버터 교반기·자켓 탱크(moomoo-dairy-equipment-cad), 라벨·굿즈(moomoo-labels)

## 발표 조작

→ · 스페이스 · 오른쪽 클릭 다음 / ← · 왼쪽 3분의 1 클릭 이전 / G 목차 / F 전체화면 / P 인쇄(PDF). 주소 끝 `#번호`로 그 장에서 시작합니다.

## 고치기

발표 스크립트는 `python3 src/script.py <폴더>`로 만듭니다. `src/slides.py`와 `src/build.py`는 2026-12-19까지 쓴 옛 발표 화면(Leaders Who Grow with AI)의 원본입니다. 지금 `index.html`은 2026-12-20 발표 화면입니다. 디자인은 `src/deck.css`, 조작은 `src/deck.js`에 있습니다. 디자인은 무무목장 웹사이트 타일 시스템(`moomoo-landing-2026/design-system`)을 씁니다.

실습 참고: `practice/claude-code.md`의 순서는 revfactory/harness-lab을 참고했고, 글과 미션은 새로 썼습니다.

구성 참고: revfactory/harness-deck(KISTI 강의)의 흐름(지침 → 스킬 → 확인 → 일 나누기)을 참고했고, 코드와 그림은 가져오지 않았습니다.

강의 문서 정본(원고, 받은 문서)은 iCloud `87.06 강의·특강/2026-12-21 우송대 하네스 엔지니어링 강의/`에 둡니다.
