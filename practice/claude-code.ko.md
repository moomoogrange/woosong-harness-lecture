# 클로드 코드로 하는 실습 · 우리 에이전트 팀 돌리기

클로드 코드가 있는 팀을 위한 안내입니다. 유료 요금제가 필요합니다. 클로드 코드가 없으면 [실습 안내서](README.ko.md)대로 에이전트 카드를 쓰던 채팅 AI에 붙여 넣으세요. 미션과 낼 것은 같습니다.

영어판: [claude-code.md](claude-code.md)

아래 회색 칸은 영어판과 같은 영어 문장입니다. 그대로 붙여 넣어도 되고 한국어로 바꿔 써도 됩니다.

## 준비

1. [mission-folders.zip](mission-folders.zip)을 내려받아 압축을 풉니다. 1~5팀은 `mission-a`, 6~10팀은 `mission-b`를 씁니다.
2. 폴더를 엽니다. 터미널에서는 이렇게 합니다.

   ```
   cd mission-a
   claude
   ```

   클로드 데스크톱 앱에서는 Code 탭을 열고 폴더를 고릅니다.
3. 이 폴더를 믿느냐고 물으면 처음에는 "No, exit"가 골라져 있습니다. ↓ 키로 "Yes, I trust this folder"에 옮기고 Enter를 누릅니다.
4. 화면 맨 아래를 봅니다. `auto mode on`이면 `manual mode on`이 될 때까지 Shift + Tab을 누릅니다. 그러면 파일을 바꾸기 전에 클로드가 먼저 묻습니다.

| 파일 | 내용 |
| --- | --- |
| `facts.md` | 지금 아는 것 |
| `CLAUDE.md` | 우리 규칙. 클로드가 시작할 때마다 읽습니다. |

파일을 쓰거나 웹사이트를 열기 전에 클로드가 물으면, 먼저 읽고 나서 답합니다. "Teach auto mode about your environment?" 창이 뜨면 "Not now"를 고릅니다.

## 1단계 · 물어보기

```
What is our mission? What do we know, and what don't we know?
```

`facts.md`를 열어 답이 맞는지 봅니다.

## 2단계 · 적어 두기

팀이 규칙 하나를 정합니다. 아래는 예입니다. "답 끝마다 사람이 확인할 것 하나를 쓴다"는 뜻입니다.

```
Add this line under "Our team rules" in CLAUDE.md: End every answer with one thing a person must check.
```

새 대화를 열고 다시 물어, 새 규칙을 지키는지 봅니다.

```
/clear
```

```
Tell us the mission in three sentences.
```

## 3단계 · 에이전트 셋 만들기

[영어판 3단계](claude-code.md#step-3--make-three-agents)에서 우리 미션의 글을 복사해 붙여 넣습니다.

| 미션 | 일하는 에이전트 둘 | 검사하는 에이전트 |
| --- | --- | --- |
| A | `rule-finder` 법 찾기, `guest-planner` 손님의 하루 | `checker` |
| B | `customer-finder` 손님 찾기, `message-writer` 메시지 쓰기 | `checker` |

`.claude/agents` 폴더에서 파일 세 개를 열어 읽고, 한 줄을 우리 말로 바꿉니다. 폴더가 안 보이면 맥 파인더에서 Cmd + Shift + . 을 누르거나, 클로드에게 보여 달라고 합니다.

그다음 `/exit`로 닫고 다시 시작해야 새 에이전트를 찾습니다.

미션 A 팀은 다시 시작하기 전에 법령 도구를 연결해도 좋습니다. [도구와 깃허브 주소](tools.md)를 보세요.

## 4단계 · 돌리고, 검사하고, 고치기

[영어판 4단계](claude-code.md#step-4--run-it-check-it-fix-it)의 글을 붙여 넣습니다. 몇 분 걸립니다. 기다리는 동안 한 땀 칸의 일을 하나 합니다.

검사 결과를 읽고 맞는 말인지 정합니다. 검사하는 에이전트도 AI라서, 가장 중요한 사실 하나는 사람이 직접 찾아봅니다. 그다음 고칠 것을 말합니다.

```
Fix number 1 and number 3. Leave the rest. Then use checker again.
```

찾은 실수가 다시 나오지 않도록 `CLAUDE.md`에 한 줄을 더합니다.

## 5단계 · 사람이 승인하기

`result.md`를 함께 소리 내어 읽고, 우리 말 같지 않은 곳을 고칩니다. 그다음에만 이유를 채워 씁니다.

```
We approve. Copy result.md to final.md and add this last line: We put our name on this because ...
```

## 더 해 보기 · 클로드에게 팀을 짜 달라고 하기

시간이 남으면 하네스 플러그인을 써 봅니다. 내 일에 맞는 팀을 제안해 줍니다.

```
/plugin marketplace add revfactory/harness
```

```
/plugin install harness@harness-marketplace
```

```
/reload-plugins
```

```
Build a harness for this project. My work is: [one sentence].
```

## 기억하기

- 파일에 실명, 전화번호, 비밀번호를 쓰지 않습니다.
- 청소년은 새로 가입하지 않습니다. 대학생 팀원 화면으로 함께 합니다.
- AI 결과는 초안입니다.

실습 순서는 [revfactory/harness-lab](https://github.com/revfactory/harness-lab)을 참고했고, 미션과 글은 새로 썼습니다.
