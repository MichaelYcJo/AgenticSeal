<p align="center">
  <img src=".claude-plugin/icon.png" width="150"
       alt="AICD 의 문장. 작은 올빼미가 붉은 밀랍 인장에 찍혀 있다">
</p>

# agentic

AI-Certified Development, 곧 AICD 를 실행하는 플러그인입니다.
에이전트들이 변경을 설계하고, 만들고, 리뷰하고, 검수합니다. 어떤 에이전트도
자기 작업을 승인하지 않고, 실행은 커밋 하나에 묶인 검수로 끝납니다.

*모든 변경은 한 AI가 만들고, 머지하기 전에 다른 AI가 인증합니다.*

*Zero Self-Approval: 어떤 AI도 자기 작업을 스스로 승인하지 않는다.*

[![tests](https://github.com/MichaelYcJo/AgenticSeal/actions/workflows/test.yml/badge.svg)](https://github.com/MichaelYcJo/AgenticSeal/actions/workflows/test.yml) · [웹사이트](https://aicd-workflows.pages.dev/ko/) · [English](./README.md) · **한국어**

agentic 은 Claude Code 플러그인입니다. 세션에 이슈 하나를 맡기면, 세션은
시작할 때 이 작업을 어떤 길로 보낼지 묻습니다. 이것이 라우팅 질문입니다.
세션이 권하는 답은 `agentic` 입니다. 이 답을 고르면 세션이 작업
항목마다 어떤 에이전트가 필요한지를 정합니다.
모든 에이전트가 필요한 항목이라면 에이전트들이 변경을 설계하고, 만들고,
리뷰하고, 마지막에 검수(inspection)합니다.
검수는 마지막 에이전트가 쓰는 판정입니다. 커밋 하나를 기준으로, 작업이
이슈와 트리에 맞는다고 적습니다. 세션이 `direct` 처럼 직접 고친 변경이거나
사용자가 브랜치를 돌려 달라고 한 경우가 아니면, 실행은 그 검수를 기록에 담은
pull request 에서 끝납니다. `main` 으로의 머지는 릴리스이므로 실행이 하지
않고, 언제나 사용자가 합니다. 릴리스 브랜치로의 머지는 사용자가 처음에 그
머지를 맡긴 경우에만 실행이 하며, 그때도 검사가 통과하고 검수가 `cleared` 인
pull request 만 머지합니다.

라우팅 질문부터 최종 검수자(inspector)의 검수까지, 위에서 말한 일 전체를
**AICD 프로세스**라고 부릅니다. 아래 그림이 그 흐름입니다. 다른
저장소에서 이 과정을 가리킬 때도 이 이름을 씁니다. 방법론의 이름이므로 번역하지
않습니다. 검수는 마지막 에이전트의 판정 하나만 뜻하고, 이 문서가 뒤에서 말하는
도장은 그 검수를 터미널에 그린 그림입니다. 리뷰 체인은 이 프로세스 안의 리뷰
회차만 가리킵니다.

```mermaid
flowchart LR
    issue([이슈]) --> routing{{라우팅 질문}}
    routing --> framer[framer: 설계와 계획]
    framer --> crafter[crafter: 단계마다 구현]
    crafter --> proofer[proofer: 리뷰 회차]
    proofer -- 지적 --> fix[crafter: fix pass]
    fix --> proofer
    proofer -- 회차 종료 --> gate[broad gate: 전체 스위트를 한 번]
    proofer -- 회차 종료 --> inspector[검수자: 검수]
    gate -. 기록 .-> inspector
    inspector --> pr([Pull request])
```

## 설치

```bash
claude
> /plugin marketplace add MichaelYcJo/AgenticSeal
> /plugin install agentic@agenticseal
```

`git` 2.30 이상과, PATH 에서 `python3` 으로 실행되는 Python 3.12 이상이
필요합니다. `agentic` 명령이 `git` 을 부르는 파이썬 스크립트이고, 그 스크립트를
`python3` 명령으로 돌리기 때문입니다.
설치하기 전에 `python3 -V` 를 한 번 돌려 보세요. macOS 의 `/usr/bin/python3`
은 3.9 이고, pyenv 나 asdf 같은 파이썬 버전 관리자를 쓰면 마지막으로 지정한
버전이 나옵니다.
Windows 의 공식 설치본은 `python3` 이라는 이름을 만들지 않으므로, 그곳에서는
`agentic.cmd` 가 `py -3` 을 쓰고, 플러그인의 훅도 `py -3` 으로 한 번 더
시도합니다.

설치는 이것으로 끝입니다. `CLAUDE.md` 에도 사용자 설정에도 아무것도 쓰지 않고,
플러그인의 훅은 플러그인과 함께 들어옵니다(*내 컴퓨터에서 도는 것*).
지우려면 `/plugin uninstall agentic` 을 실행합니다. 그 전에 따로 되돌릴 것은
없습니다.

AICD 프로세스는 에이전트 하나에게 자기 작업을 리뷰하게 하는 것과
다릅니다. 방금 쓴 것을 리뷰하는 에이전트는 자기 추론을 다시 읽게 되고, 대개 그
추론에 동의합니다. 여기서는 만드는 쪽이 리뷰하거나 검수하는 쪽이 되는 일이
없습니다. 각 에이전트는 다른 에이전트가 쓴 것을 사실이 아니라 확인할 주장으로
읽습니다 (`skills/core/SKILL.md` *Each agent judges its own target,
independently of the others*).

에이전트가 돌려주는 보고에는 주장마다 라벨이 붙습니다. `executed` 는 명령을
실제로 돌렸다는 뜻이고, `read` 는 코드나 글을 읽었다는 뜻이며, `unverified` 는
아무도 돌리지 않았다는 뜻입니다. `unverified` 인 주장에는 누가 답할지가 함께
적힙니다. 돌지 않은 검사를 통과했다고 보고하는 일은 없습니다.

### 업데이트

```
/agentic:update
```

이 명령은 갱신 명령 두 개를 맞는 순서로 돌린 뒤, 쓰던 버전과 새 버전 사이의
changelog 항목을 알려 줍니다. 동작이 바뀌는 항목과 사용자가 할 일이 있는
항목은 따로 짚습니다. 지금 세션은 시작할 때의 버전을 그대로 씁니다. 새
릴리스를 확실히 쓰려면 Claude Code 를 다시 시작합니다. `/reload-plugins` 가 새
릴리스를 불러온다는 것은 확인된 적이 없고, 그 명령이 무엇을 다시 읽는지 잰
결과는 `docs/experiments/2026-09-03-skill-preload-and-the-copy-in-force.ko.md`
에 있습니다.

손으로 하려면 같은 두 명령을 이 순서로 실행합니다.

```bash
claude plugin marketplace update agenticseal
claude plugin update agentic@agenticseal
```

첫 명령이 마켓플레이스의 사본을 새로 받고, 둘째 명령이 그 사본에서
설치합니다. 둘째 명령만 실행하면 그 사본이 마지막으로 알던 정보를 보고 이미
최신이라고 답합니다. 릴리스는 `plugin.json` 의 버전이 바뀔 때만 사용자에게
닿습니다.

`agentic pr-checks install` 이 쓴 pull request 검사는 그 pull request 의 작업
항목의 gate 기록이 이름 붙인 릴리스에서 돕니다. 검사보다 먼저 도는 workflow 의
한 단계가 그 기록을 읽고, 기록이 이름 붙인 릴리스를 받습니다. 그래서
업데이트해도 사람이 옮길 줄이 없고, 이 문단 끝의 두 workflow 만 예외입니다.
파일을 쓸 때의 릴리스, 곧 고정은 기록이 릴리스를 이름 붙이지 않은 경우,
이를테면 작업 항목이 없는 pull request 에서만 정합니다. 그 단계를 더한
릴리스보다 먼저 쓴 workflow 에는 그 단계가 없어서, 기록이 무엇을 이름 붙이든
고정된 릴리스로 돌고, 그 검사는 gate 가 쓰는 `plugin:` 줄을 거부합니다.
그 단계가 있고 v0.62.0 보다 앞선 릴리스로 고정된 workflow 는 기록에서 `iadd`
로 연 블록만 읽는데, gate 는 기록의 블록을 `aicd` 로 열어 씁니다. 그래서 그
단계는 릴리스를 읽지 못하고 검사는 고정된 릴리스로 돌며, 그 검사는 블록을
`aicd` 로 연 회차 기록을 round block 이 없다고 거부합니다. 어느 경우든
`agentic pr-checks remove` 를 실행한 뒤 `agentic pr-checks install` 을 실행하고
그 파일을 커밋하는 일을 한 번 합니다. 내 파일에 그 단계가 있는지와 어느
릴리스로 고정됐는지는 `agentic pr-checks` 가 알려 줍니다.

## 첫 작업 항목

저장소에서 Claude Code 를 열고 "#42 고쳐줘" 처럼 바꾸고 싶은 것을 평소 말로
요청합니다. 그러면 그 세션이 orchestrator, 곧 실행 전체를 이끄는 쪽이 됩니다.
orchestrator 는 코어를 읽고, 사람이 정해야 할 것을 묻고, 에이전트를 하나씩
띄우고, 실행의 기록을 관리합니다. 그 기록을 모은 것이 작업 항목이고, 작업
하나마다 `agentory/threads/` 아래에 디렉터리가 하나 생깁니다. 라우팅 질문에 답하는
것이, 실행이 띄우는 에이전트와 그 에이전트가 쓰는 토큰에 대한 사용자의
동의입니다. `agentory/` 루트가 있는 저장소에서는 플러그인의 `SessionStart` 훅이
세션마다 코어를 출력하고, 코드를 바꿔 달라는 요청과 리뷰 요청이 각각 어디서
시작하는지 적은 한 줄을 덧붙입니다. Owlery 가 Owl Chain 을 싣는 칸의 세션에는
훅이 코어를 주지 않습니다. 그 세션의 첫 단계는 Owlery 자신의 글이 정하기
때문입니다(#1691). 코드를 바꿔 달라는 평범한 요청은
`implement` 에 닿고, `implement` 는 세션을 `skills/implement/orchestration.md`
로 보냅니다. 리뷰 요청은 `code-review` 에 닿습니다.
`skills/implement/orchestration.md` 도 `code-review` 도 열지 않은 세션은 아무것도
선언하지 않으며 AICD 프로세스 밖에 있습니다.

세션이 어떤 저장소에서 처음 일할 때는 질문 네 개를 한꺼번에 먼저 묻습니다.
기록을 어디에 둘지(아래 *shared 인가 local 인가*), broad gate 가 돌릴 명령,
커밋과 pull request 를 쓸 언어, 기록을 쓸 언어입니다. 답은
`agentory/config.json` 의 키가 되고, 나중에 `/agentic:config` 로 무엇이든 바꿀 수
있습니다. 요청 하나에는 이슈를 몇 개 담든 첫 편집 전에 질문을 한 번에 모아
묻습니다. 언어 키 둘 가운데 하나라도 빠져 있으면 그 묶음에서 두 키를 모두
묻습니다. 라우팅 질문도 그 묶음에 들어갑니다. 오타 하나를 고칠 때도 요청마다
묻고, 권하는 답에 표시를 해 둡니다. 답은 넷이고, 표시가 붙는 답은
`agentic` 입니다.

- **agentic** 은 세션이 작업 항목마다 이슈와 저장소를 읽고, 어떤 에이전트를
  돌릴지 고르는 길입니다. 문서의 오타처럼 코드도, 에이전트나 검사가 읽는
  글도 건드리지 않는 변경은 `direct` 와 같이 세션이 직접 고칩니다. 어떤 길을
  왜 골랐는지는 기록으로 남깁니다.
- **complete** 는 모든 에이전트가 차례로 돌고, 이 질문 뒤로는 실행이
  사용자에게 아무것도 묻지 않는 길입니다. 실행이 사용자 대신 정한 것과
  사용자가 하도록 남긴 행동은 pull request 맨 위에 적힙니다.
- **manual** 은 네 칸을 하나씩 고르는 길입니다. 실행 도중 사용자에게 물어도
  되는지, crafter 가 만드는지, proofer 가 리뷰하는지, pull request 를 여는지를
  각각 정합니다.
- **direct** 는 세션이 에이전트도 프레임도 리뷰도 검수도 없이 직접 고치는
  길입니다.

요청의 pull request 가 `main` 이 아니라 릴리스 브랜치로 간다면, 같은 묶음에서
검사가 통과하고 검수가 `cleared` 가 된 pull request 를 세션이 그 브랜치로
머지해도 되는지도 묻습니다. 이 질문의 두 답에는 표시가 붙지 않습니다.
`main` 으로의 머지는 언제나 사용자가 합니다.

답마다 무엇이 정해지는지는 `skills/implement/routing-question.md` 에 있고,
그 답이 `agentory/threads/<id>/routing.md` 에 쓰는 행은
`skills/implement/orchestration.md` *Orchestrator: how the work is routed*
에 있습니다. pull request 의 검사는 이 파일을 읽고 브랜치가 어떤 길로
보내졌는지 압니다. 첫 질문 묶음에 답한 뒤로는 브랜치의 내용에 관한 어떤
결정으로도 실행이 멈추지 않습니다. 예외는 사용자가 `manual` 에서 실행 도중
물어도 되는 실행을 고른 경우이고, 그때 이 파일의 `Automation` 행은 `no` 로
쓰입니다. 저장소나 framer 가 답하지 못하는 질문이 생기면 세션은 질문의
기본값으로 계속 만들고, 그 기본값을 작업 항목의 `frame/questions.md` 에
적으며, pull request 본문이 그것을 밝혀 사용자가 뒤집을 수 있게 합니다.
브랜치를 돌려 달라고 한 경우에는 그 브랜치에 커밋된 작업 항목의
`frame/questions.md` 가 그것을 밝힙니다. 배포나 작업 항목 자기 브랜치가 아닌
브랜치로의 push 처럼 사용자의 컴퓨터를 떠나는 행동은 준비만 해 두고 같은
방식으로 사용자에게 남기며, 실행은 pull request 까지, 또는 돌려줄 브랜치까지
갑니다. 사용자가 맡긴 릴리스 브랜치로의 머지는 이렇게 남기는 행동이 아닙니다. 다만
작업 항목 자기 브랜치의 push 와 pull request 열기, 그리고 플러그인 문서가
실행에 시키는, 저장소 자체의 pull request 와 이슈와 CI 에 하는 쓰기는
기다리지 않습니다. pull request 본문을 고쳐 쓰는 일이나 미룬 지적을 맡은
이슈에 다는 코멘트가 그런 쓰기의 예입니다. 실행
도중에 사용자가 한 말은 그 자리에서 반영하고, pull request 로 미루지
않습니다.

그다음 에이전트들이 차례로 일합니다. framer 는 설계를 맡는 에이전트입니다.
저장소를 읽고 설계(design), 계획(plan), 질문(questions)을 씁니다. 그 뒤에
내려진 결정, 이를테면 사용자가 한 말이나 프레임을 바꾸는 리뷰 지적은 다음
에이전트가 프레임을 읽기 전에 프레임 본문에 그 자리에서 고쳐 쓰이고,
에이전트마다 그렇게 고쳐진 프레임을 읽습니다. 결정이 설계의 선택을
열어 둘 때만 framer 에게 돌아갑니다. crafter 는
만드는 에이전트입니다. 계획의 단계(phase)마다 만들고 커밋한 뒤, 무엇을
돌렸고 무엇을 돌리지 않았는지 보고합니다. proofer 는 리뷰하는 에이전트입니다.
커밋된 diff 를 읽고 지적을 회차 기록에 적습니다. crafter 는 fix pass, 곧
지적을 고치는 회차에서 지적마다 답합니다. 회차가 끝나면 세션이 broad gate 를
한 번 돌리기 시작하고, 그 옆에서 검수자를 띄웁니다. broad gate 는 전체 스위트,
lint, 타입 검사를 한꺼번에 돌리는 실행입니다. 검수자는 주장을 다시 돌려 보고,
변경을 이슈와 트리에 견주어 읽고, 판정 직전에 broad
gate 의 기록을 읽습니다. 그다음 pull request 가 열립니다. `agentory/config.json`
의 `Test runner` 키가 pull request 워크플로의 검사 하나를 가리키면, 세션은
broad gate 를 돌리지 않습니다. 그 검사가 pull request 의 head 에서 통과한 것이
증거이고, 검수자는 gate 기록을 읽지 않으며, `agentic pr-wait` 가 그 검사를
읽습니다.

검수자의 판정이 합격(`cleared`)이면 검수자가 도장을 쌓아 두고, 세션의 턴이 끝날
때 플러그인의 `Stop` 훅이 그 도장을 터미널에 그립니다. 도장에는 커밋,
브랜치, base, 작업 항목, broad gate 를 돌린 커밋, 리뷰 회차 수가 적힙니다.

![합격한 작업 항목이 그리는 도장. 올빼미의 붉은 밀랍 인장 옆에 SEALED 와 tree, base, item, gate, rounds 를 적은 판이 있다](assets/seals/owl.png)

훅이 그리지 못했으면 검수자의 보고가 `agentic stamp --from <path>` 를 알려
주고, 그 명령으로 손으로 그립니다. 도장을 언제 그리고 언제 그리지 않는지는
`docs/checks/the-stamp.md` 에 있습니다.

### shared 인가 local 인가

처음 설정에서 기록을 어디에 둘지 묻는 질문의 답은 셋입니다.

| 답 | `agentory/` 가 있는 자리 | 포기하는 것 |
|---|---|---|
| shared, records only (기본값) | `<repo>/agentory/`. 커밋한다 | pull request 검사. 따로 더할 때까지 |
| shared, with pull-request checks | `<repo>/agentory/` 에 커밋하고, `.github/workflows/hygiene.yml` 도 둔다 | 없다 |
| local | `$(git rev-parse --git-common-dir)/agentory/`. git 디렉터리 아래다 | CI, 그리고 빈 채로 시작하는 다른 기계와 다시 받은 클론 |

local 모드에서는 기록을 커밋하지 않으므로 pull request 검사가 읽을 기록이
없습니다. 그래서 `skills/core/SKILL.md` *Judgment is not licence to skip a
party* 표의 네 행은 `agents/inspector.md` 에서 **Read the gate's record.**
로 시작하는 검수자의 단계와 작업을
이끄는 세션이 따르는 지침만이 지키며, 이것이 local 모드의 한계입니다.

local 모드는 이 플러그인의 파일이 트리에 있으면 안 되는 저장소에 맞습니다.
회사 저장소나 남의 프로젝트에 기여할 때가 그렇습니다. 무엇을 얻고 무엇을
잃는지는 `docs/layout/one-root-by-lifetime.ko.md` *shared 인가 local 인가* 에
다 있습니다.

저장소에 이미 자기 `agentory/` 가 있으면(Python 패키지가 그 예입니다) 플러그인은
그 디렉터리를 건드리지 않고, local 만 고를 수 있습니다.

**바꾸는 것은 명령 하나입니다.** 명령은 루트를 옮기고 그 이동을 스테이지까지
하며, 커밋은 사용자가 합니다.

```bash
agentic mode            # 루트가 어디 있는지, agentory/config.json 과 맞는지
agentic mode local      # 루트를 트리 밖으로 옮긴다
agentic mode shared     # 루트를 트리 안으로 옮긴다
agentic mode --check    # 아무것도 쓰지 않고, 둘이 어긋나면 0 이 아닌 값으로 끝난다
```

shared 로 옮겨 커밋하면 기록은 히스토리에 영영 남습니다. 그 커밋 전에
되돌리는 길은 `skills/config/SKILL.md` *Before switching to shared, say what
cannot be undone* 에 있습니다. 손으로 옮기는 두 명령은 루트 안의
`agentory/README.md` 에 있고, 처음 설정이 `templates/setup/agentory-README.md` 에서 그
파일을 만듭니다.

pull request 검사는 따로 있는 명령입니다.

```bash
agentic pr-checks           # .github/workflows/hygiene.yml 이 이 플러그인의 것인지
agentic pr-checks install   # 지금 쓰는 릴리스로 고정해 쓰고 스테이지한다
agentic pr-checks remove    # 이 플러그인이 쓴 파일을 뺀다
```

local 로 옮긴 뒤에도 워크플로 파일은 트리에 남습니다. 어느 릴리스에 고정된
파일이 그곳에서 통과하는지, 통과하지 못하는 파일의 고정은 어떻게 바꾸는지는
`docs/layout/one-root-by-lifetime.ko.md` *shared 인가 local 인가* 에 있습니다.

local 의 기록은 사용자가 직접 옮기는 사본으로만 다른 기계에 갑니다.

```bash
agentic export              # 루트를 클론 옆의 agentory-<repo>-<date>.zip 으로 쓴다
agentic import <그 zip>     # 사본을 받아 들이고, 아무것도 덮어쓰지 않는다
```

같은 이름의 파일이 이미 있는데 바이트가 다르면, 받은 사본은 그 옆에 놓입니다.
`follow-up.md` 옆의 `follow-up.incoming.md` 가 그 예이고, import 가 그런
파일을 알려 줍니다. zip 이 이 저장소에서 나왔는지 알 수 없으면 import 는
아무것도 쓰지 않고 멈춥니다. 경우마다 쓰는 플래그는 `agentic import --help` 가
알려 줍니다. 사본이 동기화가 아닌 이유는
`docs/layout/one-root-by-lifetime.ko.md` *shared 인가 local 인가* 에 있습니다.

## 동작 방식

모든 에이전트와, `agentory/` 루트가 있는 저장소의 모든 세션은 코어
`skills/core/SKILL.md` 를 가지고 시작합니다.
코어는 모든 참여자가 판단의 기준으로 삼는 가치를 담은 파일입니다. 나머지는
필요한 단계에서 스킬로 불러오거나, 모델의 컨텍스트 밖에서 `agentic` 명령이나
pull request 의 검사로 돕니다.
[컨텍스트 파일에 관한 연구](https://arxiv.org/abs/2602.11988)에 따르면 컨텍스트 파일은
대체로 작업 성공률을 높이지 못하면서 추론 비용을 20% 넘게 늘립니다.

### 누가 무엇을 하나

| 누구/무엇 | 따르는 스킬 | 무엇인가 |
|---|---|---|
| **framer** (서브에이전트) | `core`, `agent-contract` | 아무도 만들기 전에 작업 항목의 설계, 계획, 질문을 쓰고, 코드는 쓰지 않는다 ([`agents/framer.md`](agents/framer.md)) |
| **crafter** (서브에이전트) | `core`, `agent-contract` | 프레임에 맞춰 단계 하나를 만들거나, 리뷰 회차 하나를 놓고 fix pass 를 한 번 돈다 ([`agents/crafter.md`](agents/crafter.md)) |
| **proofer** (서브에이전트) | `core`, `agent-contract` | 커밋된 diff 를 리뷰한다. 이슈와 코드에 비추어 먼저 보고 프레임에 비추어 그다음에 보며, 회차마다 회차 기록을 쓴다 ([`agents/proofer.md`](agents/proofer.md)) |
| **tracer** (서브에이전트) | `core`, `agent-contract` | `agentory/parity.json` 을 선언한 저장소에서, 원본 코드가 하는 일을 판정 없이 좌표가 붙은 사실로 기록한다 ([`agents/tracer.md`](agents/tracer.md)) |
| **inspector** (서브에이전트, Opus) | `core`, `agent-contract` | broad gate 와 함께 돌며 변경을 이슈와 트리에 견주어 읽고, 판정 전에 gate 의 기록을 읽은 뒤(`Test runner` 가 CI 검사를 가리키면 옆에서 도는 gate 도 기록도 없다), 판정인 `inspection.md` 를 쓴다 ([`agents/inspector.md`](agents/inspector.md)) |
| 스킬 | — | 에이전트가 첫 호출부터 갖는 스킬은 왼쪽 열에 있다. `code-review`, `commit-pr-convention`, `implement`, `legacy-parity`, `settle`, `verify`, `writing-style` 은 작업이 요구할 때 세션이 알아서 로드하고, 에이전트는 각 스킬을 그것을 가리키는 단계에서 연다. 나머지는 사용자가 이름을 불러 실행하며, 아래 *명령* 에 있다 |
| 코어 | — | `skills/core/SKILL.md` 다. 모든 에이전트가 미리 받고, `agentory/` 루트가 있는 저장소의 세션마다 플러그인의 `SessionStart` 훅이 출력한다. 다만 환경에 Owlery 의 `OWLERY_CHAIN` 이 있는 세션은 뺀다. 그래서 사용자의 `CLAUDE.md` 에는 아무것도 쓰지 않는다. 응답 언어는 정하지 않는다 |

### 에이전트가 가진 도구

에이전트가 가진 도구는 그 에이전트 정의 파일의 `tools:` 목록이 정합니다.
셸, 파일 읽기, 쓰기, 편집, 검색, 노트북 편집, 백그라운드 실행을 지켜보고
멈추는 도구, `ToolSearch`, `WebFetch`, `WebSearch` 입니다. 에이전트는 세션의 다른 도구를
갖지 않습니다. 세션이 불러온 MCP 서버와 커넥터는 세션의 것으로 남으므로, 그
도구 이름이 에이전트의 호출마다 따라붙지 않습니다. 에이전트는 다른
에이전트를 띄우지 않고 `Skill` 로 스킬을 불러오지도 않습니다. 스킬은 그
스킬을 가리키는 단계에서 파일을 직접 엽니다.

외부 트래커에 있는 티켓은 세션을 거쳐 에이전트에 닿습니다. 세션이 자기
커넥터로 티켓을 읽고, 에이전트에 필요한 내용을 띄우는 프롬프트에 적거나
프롬프트가 가리키는 파일에 적어 넘깁니다.

MCP 서버 하나를 에이전트 하나에만 열려면 그 서버를 `agentic-<name>` 이라는
이름으로 등록합니다. `<name>` 은 `crafter`, `framer`, `proofer`,
`inspector`, `tracer` 가운데 하나입니다. 세션이 불러오는 MCP 설정이면
어디든 됩니다. 저장소의 `.mcp.json`, `--scope project`, `--scope local`,
`--scope user` 를 붙인 `claude mcp add`, `--mcp-config` 가 그렇습니다. 정의
파일마다 목록이 `mcp__agentic-<name>__*` 항목으로 끝나므로, 그 에이전트는
서버의 도구를 모두 가지되 검색해서 찾을 때까지 미뤄 두고, 플러그인의 다른
에이전트는 그 도구를 갖지 않습니다. 세션은 불러온 다른 서버와 마찬가지로 그
도구를 갖고, `.mcp.json` 에 적은 서버는 Claude Code 가 사람마다 한 번 승인을
묻습니다. 그 이름의 서버가 없으면 이 항목은 아무것도 가리키지 않고 비용도
들지 않습니다.

### 리뷰 체인

지적을 찾는 회차의 proofer 는 아무것도 모르는 상태에서 시작합니다. 새로 띄운
서브에이전트라서 변경을 만든 대화가 닿지 않고, diff 와 작업 항목의 기록
전체(프레임, `gaps.md`, `changelog.md` 등)와 앞 회차의 기록만 읽습니다. 검증
회차는 그 회차가 답하는 기록을 쓴 proofer 를, 그 에이전트의 맥락이 작은 동안
이어 받아 돌리고, 이어 받은 proofer 는 새 대상에서 판정을 모두 다시
내립니다(`skills/code-review/orchestration.md`). 회차마다
`trail/rounds/round-N.md` 가 남고, crafter 는 지적마다 고쳤다(fixed), 근거를
들어 받아들이지 않았다(rejected), 정해 둔 곳으로 넘겼다(deferred) 가운데
하나로 닫습니다. 실행은 마지막 수정과 작업 항목의 기록을 다시 읽는 검증
회차로 끝납니다. 마지막 수정이 기록만 건드렸거나 개수로 보아 작으면, 검증
회차 대신 inspector 가 그 수정을 읽습니다
(`skills/code-review/orchestration.md` *Orchestrator: the run ends with a
verifying round*). `should` 는 고치는 양이 작을 때만 그 실행에서
고치고, 그 수정은 inspector 가 읽거나 열린 `must` 가 있으면 그 `must` 의 수정이
부르는 검증 회차가 읽습니다. 그렇지 않으면 이슈로 넘기므로, `should` 의 수정만
읽으려는 회차는 돌지 않습니다.

회차가 끝나면 세션이 pull request 가 담을 커밋에서, 또는 뒤에 작업 항목의
기록만 이어지는 커밋에서 broad gate 를 한 번 돌립니다. 에이전트는 이것을
돌리지 않습니다. 리뷰 도중에 돌린 전체 실행은
다음 수정이 들어오면 쓸모가 없어지기 때문입니다(`docs/running/the-broad-gate.md`).
`Test runner` 가 CI 검사를 가리키면 그 검사가 broad gate 이고, 세션은 돌리지
않습니다. 검수자는 broad gate 의 기록을 읽고 변경을 이슈에 견주어 읽은 뒤 판정을 씁니다.
판정은 `cleared`, 트리와 어긋난 곳을 짚은 `withheld`, 사용자에게 묻는 질문을
단 `undecided` 가운데 하나입니다. pull
request 는 작업 항목이 `cleared` 를 받은 뒤에 열립니다. 본문은 그 판정이 난 뒤
`agentic pr-body` 가 쓰는 결과 보고이고, 어느 검수도 읽지 않습니다. 본문은
`pr.md`, 기록의 원문, 작업 항목이 커밋한 스크린샷마다 하나씩 단 링크, 리뷰
라운드가 있으면 끝난 단계를 그린 흐름도로 이뤄지고,
`Pull request inspection mark` 키가 `yes` 이면 검수 표시(inspection mark)가
붙습니다. 두 언어 키가 서로 다른 언어를
가리키면 본문은 pull request 언어로 쓴 `pr.<lang>.md` 로 시작합니다. pull
request 검사를 설치한 곳에서는, 리뷰 준비가 된 pull request 라도 맨 위
커밋에서 합격한 검수가 없거나, 마지막 수정을 어느 회차도 읽지 않았거나,
본문이 그 커밋에서 `agentic pr-body` 가 만드는 본문과 다르면 검사가 실패합니다
(`skills/core/SKILL.md` *Judgment is not licence to skip a party*). **체인은
pull request 에서 끝나고, 머지는 그 뒤에 옵니다. 머지는 사용자가 하거나,
사용자가 맡긴 경우에는 실행이 릴리스 브랜치로 합니다.**

### 기록이 남는 곳

기록은 세션이 아니라 저장소에 남으므로, 다음 세션은 그 기록에서 시작합니다.
`agentory/`(위의 *shared 인가 local 인가* 가 자리를 정하는 폴더)에는
`agentory/config.json` 처럼 작업 항목보다 오래 사는 것이 있고, 작업
항목마다 그 전부가 `agentory/threads/<id>/` 아래에 있습니다. 라우팅 답, 프레임,
단계와 회차의 기록, 마무리 메모, 검수입니다. 파일 하나하나는
`docs/layout/the-record-layout.md` *agentory/* 와 *agentory/threads/<work-item-id>/* 에
있습니다. 작업 항목의 설계가 저장소의 `docs/` 정책서와 어떤 관계인지는
`skills/implement/SKILL.md` *Document layout* 에
있습니다.

정책서가 적은 규칙은 그 규칙을 지키는 테스트를 가리키는 `check:` 줄로
끝납니다. `agentic rules --check` 는 없는 대상을 가리키는 줄이 있으면 0 이 아닌
값으로 끝납니다.

### 마이그레이션

기존 코드베이스의 동작을 옮겨 오는 저장소는 `agentory/parity.json` 에 원본과 기준
커밋을 적어 선언합니다. 그러면 판단할 때마다 정책서와 원본, 새 코드를 나란히
놓고 보며, 정책서가 말하지 않는 곳에서는 원본의 동작을 지킵니다. 원본의 사실은
tracer 가 가져옵니다. 프레임은 옮기는 진입점마다 원본이 내보내는 것을 하나씩
적고, 리뷰는 원본에서 출발해 새 코드 쪽으로 따라가며 읽습니다. 그래서 원본은
내보내는데 새 코드가 빠뜨린 항목은 설계가 이름을 적지 않았어도 지적이
됩니다. 세션이 저장소를 처음 설정할 때 한 번 물어보고, 나중에
정하려면 `/agentic:parity-setup` 을 실행합니다. 원본을 체크아웃한 경로는
커밋되는 파일에 들어가지 않고 `~/.claude/agentic/parity-paths.json` 에
저장됩니다. 방법은 `skills/legacy-parity/SKILL.md` 에 있습니다.

## 내 컴퓨터에서 도는 것

사용자 컴퓨터에서 도는 것은 사용자나 세션이 시작하는 `agentic` 명령, 그리고
Claude Code 가 자기 이벤트에 맞춰 돌리는 플러그인의 훅입니다.

**플러그인은 훅을 `hooks/hooks.json` 에 등록해 함께 내보내고, 그중
사용자 설정에 쓰는 훅은 없습니다.**

- **`SessionStart`** 는 세션이 시작할 때, 그리고 `/clear` 나 압축(compaction)
  뒤에 다시 `hooks/core-start.py` 를 돌립니다. 세션의 저장소에 `agentory/` 루트가
  있으면 `skills/core/SKILL.md` 를 세션의 컨텍스트에 찍습니다. 그 위에는
  플러그인 버전을 적은 줄이, 아래에는 일을 어디서 시작하는지 적은 줄이 하나씩
  붙습니다. 플러그인 루트의 경로가 길어서 출력이 하네스가 훅 출력에 두는 한도를
  넘게 되면, 세션이 열어 볼 코어 파일을 적은 한 줄을 대신 찍고 그 아래에 일을
  어디서 시작하는지 적은 같은 줄을 붙입니다. 다른 곳에서는 아무것도 찍지
  않고, 환경에 비어 있지 않은 `OWLERY_CHAIN` 이 있는 세션에서도 찍지 않습니다.
  이 변수는 Owlery 데스크톱 앱이 Owl Chain 을 싣는 칸에 두는 것입니다(#1691).
- **`Stop`** 은 메인 세션의 턴이 끝날 때마다 `stamp.py --stop` 을
  돌립니다. 세션이 일하는 클론에 쌓인 도장을 하나씩 한 번 그리고, 쌓인 것이
  없으면 아무 말도 하지 않습니다.
- **`Stop`** 은 메인 세션의 턴이 끝날 때마다
  `hooks/wait-for-spawned-agents.py` 도 돌립니다. 그 턴의 백그라운드 작업
  목록과 Claude Code 가 설정하는 `CLAUDE_CODE_SESSION_ATTENDED` 변수를
  읽습니다. 이 변수가 `0` 이면 `claude -p` 처럼 세션을 지켜보는 사람이 없다는
  뜻입니다. 그 상태에서 플러그인의 에이전트가 실행 중으로 올라 있고 저장소에
  `agentory/` 루트가 있으면 턴 종료를 거절합니다. 그래서 세션은 종료하면서
  에이전트를 잃는 대신 에이전트가 돌려줄 결과를 기다립니다
  (`docs/running/the-run.md` *The handoff*). 아무것도 쓰지 않고, 사람이 지켜보는
  세션은 거절하지 않습니다. 다른 곳에서는 아무것도 찍지 않습니다.
- **`PreToolUse`** 는 `AskUserQuestion` 호출마다 그 앞에서
  `hooks/ask-under-automation.py` 를 돌립니다. 세션이 질문하는 worktree 에
  브랜치가 체크아웃된 작업 항목의 `routing.md` 를 읽습니다. 그 파일의
  `Automation` 행이 `no` 가 아니거나 행이 아예 없고, 그 작업 항목의
  `inspection.md` 가 HEAD 에서 cleared 로 읽히지 않으면 (cleared 로 읽히면
  실행이 끝난 것입니다), 질문마다 같은 줄에 `No default:` 와 이유를 적지 않은
  그 호출 하나를 거절합니다. 클론의 다른 worktree 는 플러그인의 에이전트를
  띄운 적이 있는 세션에 대해서만 읽습니다(다음 항목). 그때에도
  `routing.md` 에 `Answered <date> by the orchestrator, before the first
  edit.` 줄이 정확히 한 번 있고, `Automation` 행이 `no` 가 아니며,
  `inspection.md` 가 그 worktree 의 HEAD 에서 cleared 로 읽히지 않는 작업
  항목만 셉니다. 호출한 자리에 체크아웃된 작업 항목이 `no` 로 읽히면 어느 쪽
  읽기로도 거절하지 않습니다. 거절은 실행이 지킬 규칙(`docs/running/the-run.md`
  *The run*)과 호출을 통과시키는 꼴을 세션에 알려 줍니다. 턴을 끝내지는
  않습니다. 세션은 거절을 읽고 이어서 갑니다. 다른 곳에서는 아무것도 찍지
  않습니다.
- **`PreToolUse`** 는 `Agent` 호출마다 그 앞에서
  `hooks/spawn-marks-orchestrator.py` 를 돌립니다. 메인 세션이 `agentory/`
  루트가 있는 저장소에서 플러그인의 에이전트를 띄우면, 위의 훅이 있는지만
  보는 빈 파일을 `<git-common-dir>/agentic-session-marks/` 아래에 세션 이름으로
  씁니다. 아무것도 찍지 않고 아무것도 거절하지 않습니다.
- **`PostToolUse`** 는 세션이나 서브에이전트의 `Edit` 호출마다 그 뒤에
  `hooks/edit-leaves-copies.py` 를 돌립니다. 고친 파일이 `agentory/` 루트 아래
  작업 항목의 기록이고 그 `trail/` 밖에 있으며 `inspection.md` 가 아니면,
  편집이 바꾼 단어를 고친 파일을 포함한 그 작업 항목의 같은 종류 기록에서
  찾습니다. 그 단어가 아직 남아 있는 자리를 줄 번호와 함께 편집한 쪽에 알려
  주고, 그 자리가 같은 사실을 적고 있는지는 편집한 쪽이 판단합니다.
  아무것도 거절하지 않습니다. 다른 곳에서, 그리고 그런 자리를 찾지 못하면
  아무것도 찍지 않습니다.

명령은 모두 `python3 "<script>" || py -3 "<script>" || exit 0` 꼴이고,
스크립트는 플러그인 자기 디렉터리 아래에 있습니다. 그래서 업데이트하면 훅도
모두 함께 옮겨 갑니다. 끝의 `exit 0` 때문에 각 명령은 무슨 일이 있어도 0 으로
끝나고, 턴을 끝내는 훅은 없습니다. `PreToolUse` 훅은 호출 하나를 거절할
뿐이고, 그 뒤 세션은 이어서 갑니다. 두 번째 `Stop` 훅은 거절을 찍어서
지켜보는 사람이 없는 턴을 이어 가게 합니다.

다른 세션이 쓰고 있는 작업 트리의 브랜치를 한 세션이 바꾸는 것은 아무것도
막지 않습니다. 동시에 도는 세션에는 각자 worktree 를 하나씩 주세요.

에이전트는 Claude Code 의 Bash 도구로, 사용자의 권한 설정 아래에서 명령을
돌립니다. Claude Code 의 파서가 읽지 못하는 명령 줄은 사용자가 승인해야 돌고,
실행은 사용자가 답할 때까지 기다립니다. 그래서 에이전트는 모두 bash 와
zsh 가 똑같이 읽는 평범한 POSIX 문법으로 명령을 씁니다
(`skills/agent-contract/SKILL.md` 21번 규칙). 에이전트는 임시 파일을
`<scratchpad>/<work-item-id>/` 아래 자기 디렉터리에 두고, crafter 는 단계와
fix pass 마다 디렉터리를 하나씩 따로 씁니다. 에이전트는 자기 디렉터리도
세션의 scratchpad 도 지우지 않습니다. orchestrator 가 pull request 를 연
뒤에 그 작업 항목의 디렉터리를 지우고, 그 뒤 pull request 를 고칠 때마다
다시 지웁니다.

훅은 모두 사용자의 코드나 경로, 프롬프트를 어디로도 보내지 않습니다.
`SessionStart` 훅이 찍는 것, `PreToolUse` 훅이 호출을 거절하며 내놓는 이유,
`PostToolUse` 훅이 알려 주는 자리는 세션이 연 파일처럼 그 세션의 컨텍스트에
들어갈 뿐입니다. 다음 부수 효과는
밝혀 둡니다. 검수자가 `cleared` 로 읽히는 `inspection.md` 에 한 번 돌리는
`agentic stamp --inspection` 은 도장에 들어갈 값을
`<git-common-dir>/agentic-stamp/` 아래에 쓰고, 도장 훅은 그린 뒤 그 파일의
이름을 바꿀 뿐 지우지 않습니다. 감사한 커밋이 작업 항목 브랜치에 없어 거절된
`cleared` 는 어느 모드에서든 `<git-common-dir>/agentic-stamp-refused/` 아래에 빈
파일을 남깁니다. 이 파일도 지우는 것이 없습니다. `Agent` 훅은 플러그인의
에이전트를 띄운 세션마다 빈 파일 하나를 `<git-common-dir>/agentic-session-marks/`
아래에 남기고, 이 파일도 지우는 것이 없습니다. 코드도 경로도 프롬프트도 담지
않습니다.

훅은 모두 네트워크를 타지 않습니다. 아래 자리가 네트워크를 탑니다. 이것들은
명령이나 AICD 프로세스의 단계입니다. 그래서 사용자나 세션이 시작할 때
돌고, 마지막 행만은 pull request 마다 사용자의 CI 에서 돕니다.

| 무엇이 | 어디로 | 무엇을 보내나 | 언제 |
|---|---|---|---|
| `/agentic:update` ([`skills/update/SKILL.md`](skills/update/SKILL.md)) | GitHub | `claude plugin marketplace update` 가 마켓플레이스가 받아 둔 이 저장소의 사본을 새로 받고, `claude plugin update` 가 그 사본에서 설치한다. 그다음 토큰 없이 `curl` 을 한 번 보내, 그 사본을 받아 온 저장소의 릴리스 목록을 GitHub 공개 API 에서 읽는다 | 사용자가 명령을 실행할 때 |
| `agentic cost --post` ([`docs/running/measuring-a-run.md`](docs/running/measuring-a-run.md)) | 사용자 저장소의 pull request 와 이슈. 사용자의 `gh` 로그인으로 닿는다 | `--work-item` 을 붙이면 `gh pr list` 로 작업 항목의 `routing.md` 가 적은 브랜치의 pull request 를 찾아, 열린 것 중 가장 최근 것에, 열린 것이 없으면 머지된 것 중 가장 최근 것에, 그것도 없으면 닫힌 것 중 가장 최근 것에 `gh pr comment` 로 댓글을 하나 단다. `--label` 을 붙이면 `gh issue list` 로 그 라벨이 붙은 이슈를 찾고, 열린 이슈 하나에 `gh issue comment` 로 댓글을 하나 단다. 댓글은 `<!-- agentic-cost-reading -->` 줄로 시작하고, orchestrator 가 쓴 문장과 에이전트의 수치가 들어가고, 수치를 읽은 트랜스크립트는 하나하나 경로가 아니라 파일 이름으로만 적힌다. `--work-item` 을 붙이면 작업 항목의 디렉터리와 브랜치도 적히고, 세그먼트를 띄운 프롬프트가 함께 적은 다른 작업 항목의 디렉터리 이름도 적힌다. 다른 작업 항목은 기록 디렉터리와, 푸시했든 하지 않았든 모든 로컬 브랜치에서 읽는다. 명령의 글은 들어가지 않는다. 가장 오래 걸린 호출은 초와 종류로만 적힌다. `--work-item` 을 붙이면 올리든 올리지 않든 먼저 `gh api --paginate` 로 그 pull request 나 이슈의 댓글을 모두 읽는다. 이슈를 새로 열지는 않고, `--work-item` 도 `--label` 도 없으면 올릴 곳이 없어 거절한다 | `--work-item` 을 붙여, 작업 항목의 실행이 끝날 때 orchestrator 가 돌린다. 릴리스 때도, 릴리스 pull request 가 머지되기 전에, 그 릴리스에 담긴 작업 항목마다 다시 돌린다. 사용자가 직접 쳐도 돈다. 브랜치에 pull request 가 없거나, 그 라벨이 붙었던 이슈가 저장소에 한 번도 없었거나, `gh` 가 없으면 아무것도 올리지 않는다 |
| `--inspecting` 없이 돌리는 `chain_check.py`, 곧 orchestrator 와 proofer 가 `--worktree` 로 읽는 실행 ([`skills/code-review/scripts/chain_check.py`](skills/code-review/scripts/chain_check.py)) | 사용자 저장소의 pull request. 사용자의 `gh` 로그인으로 닿는다 | `gh pr view --json isDraft` 로 브랜치의 pull request 가 draft 인지 묻는다. `agentic gate` 는 이 검사를 `--inspecting` 을 붙여 돌리므로, pull request 의 상태를 읽지 않고 `gh` 에 아무것도 묻지 않는다 | 그런 실행이 GitHub Actions 밖에서 돌 때마다. `gh` 가 PATH 에 없으면 묻지 않는다 |
| `agentic settle` ([`skills/settle/SKILL.md`](skills/settle/SKILL.md)) | 사용자 저장소의 릴리스와 pull request. 사용자의 `gh` 로그인으로 닿는다 | 저장소의 릴리스를 `gh api --paginate` 로 읽는다. local 모드에서는 브랜치마다 한 번씩 `gh pr list --head <branch> --state merged` 도 보낸다 | 릴리스는, 릴리스된 작업 항목의 디렉터리에 changelog 가 있고 그 디렉터리를 지우려 할 때 릴리스 노트를 찾으려고 읽는다. pull request 는 local 모드에서 어느 브랜치가 머지되었는지 알려고 읽는다 |
| AICD 프로세스 자체의 단계 ([`skills/code-review/orchestration.md`](skills/code-review/orchestration.md), [`skills/code-review/gate-to-pull-request.md`](skills/code-review/gate-to-pull-request.md)) | 사용자 저장소. 사용자의 `git` 과 `gh` 로그인으로 닿는다 | 이슈와 그 댓글, 최신 릴리스 노트를 읽는다. 작업 항목의 브랜치를 push 하고, `gh pr create` 로 pull request 를 열고, 그 본문을 고쳐 쓰고, 상태와 검사 결과를 읽고, GitHub Actions 워크플로 실행을 시작하기도 한다. 사용자가 릴리스 브랜치로의 머지를 맡겼다면 `agentic pr-merge` 가 저장소의 기본 브랜치와, GitHub 가 base 와 head 를 비교한 결과를 읽고, `gh pr merge` 로 pull request 를 그 브랜치에 squash 머지한다. 커밋하기 전에, 그리고 언어를 묻는 두 질문 옆에 보여 주려고 최근 pull request 목록을 본다. 릴리스 뒤에 작업 항목을 정리(settle)할 때 측정이 필요한 것이 있으면 이슈를 열기도 한다 | 이슈는 실행마다 읽는다. push 와 pull request 는 라우팅이 pull request 를 연다고 답한 곳에서만 일어나고, 머지는 작업 항목의 `routing.md` 가 `Merge` `the orchestrator` 로 읽히는 곳에서만 일어난다 |
| `agentic pr-checks install` 이 쓰는 pull request 검사 (`.github/workflows/hygiene.yml`) | GitHub. 사용자의 CI 러너에서 닿는다 | 이 플러그인의 저장소를, 그 파일을 쓴 릴리스에서 `git clone --depth 1` 로 받고, 작업 항목의 gate 기록이 다른 릴리스를 이름 붙였으면 그 릴리스를 한 번 더 받는다 | 검사를 설치한 저장소에서 pull request 마다 |

사용자 컴퓨터에서 사용자나 세션이 시작하지 않아도 도는 것은 플러그인의 훅뿐입니다. 위
표에서 사용자 자신의 `gh` 로그인으로 닿는 행은 모두 사용자가 일하는 저장소에만
닿습니다. AICD 프로세스의 단계는 그 저장소에 브랜치를 코드째 push 하고
pull request 의 글을 올립니다. 그 일을 하려고 있는 단계입니다.

## 명령

아래는 사용자가 직접 돌리는 것입니다. `agentic` 명령은
플러그인이 켜져 있는 동안 Claude Code 의 Bash 도구가 쓰는 PATH 에 있으므로,
세션에서 `!` 뒤에 치거나 세션에게 돌려 달라고 하면 됩니다.

| 명령 | 하는 일 |
|---|---|
| `agentic deferrals . [--kind all]` | `unverified` 행이 미뤄 둔 검사의 실행기 단어에 맞는 CI 파일과 훅의 줄을 하나씩 짚고, 무엇이 맞든 0 으로 끝난다. 그 검사를 실제로 돌리는지는 CI 파일을 직접 열어 읽는다 (`skills/verify/SKILL.md` *The answerer has to exist*) |
| `agentic unverified .` | `unverified` 라벨이 열어 둔 행을, 어느 작업 항목에 있고 누가 답하기로 했는지와 함께 나열한다 (`docs/checks/the-unverified-record.md`) |
| `agentic cost --latest` | 세션의 시간이 어디에 쓰였는지 트랜스크립트에서 읽어 알려 준다 (`skills/verify/SKILL.md` *The cost of a run that repeats*) |
| `agentic cost --segments <트랜스크립트>` | 실행의 세그먼트마다, 다시 이어 받은 에이전트의 트랜스크립트는 조각마다, 그 에이전트 자신의 트랜스크립트에서 읽은 행을 하나씩 찍는다 (`docs/running/measuring-a-run.md`) |
| `agentic cost --work-item <디렉터리>` | 작업 항목의 세그먼트 가운데 pull request 의 어느 댓글도 이름을 적지 않은 것마다 행을 하나씩 찍는다. 세그먼트는 그 에이전트를 띄운 프롬프트가 작업 항목의 디렉터리나 브랜치를 적었는지로 찾는다. `--post --says <파일>` 을 붙이면 그 행들을 올린다 (`skills/verify/orchestration.md` *Measure the run, and feed the flow log*) |
| `agentic settle [--apply]` | 릴리스된 작업 항목의 커밋이 바꾼 정책 문서의 절을 절마다 병합 순서대로 보여 주고, `--apply` 를 주면 정리가 끝난 디렉터리를 지운다 (`skills/settle/SKILL.md` *The settling session's procedure*) |
| `agentic fold [--ceiling <n>]` | 정책서마다 한 번에 읽히는 크기인지와 색인이 그 문서를 가리키는지를 `agentory/config.json` 의 `Document token ceiling` 키와 `Policy root` 키에 견주어 확인한다 (`templates/setup/config.md` *The fold's values*) |
| `agentic rules <doc>` · `agentic rules --check` | 문서의 절마다 `check:` 줄이 가리키는 테스트를 찍거나, 대상이 사라진 줄을 하나씩 짚고 0 이 아닌 값으로 끝난다 (`skills/settle/rule-changes.md` *A rule has one shape*) |
| `agentic pact [ROOT]` | pact, 곧 여러 저장소가 함께 지키는 계약을 가진 저장소에서, 그 pact 에 서명한 저장소가 모두 아직 그것과 맞는지 확인한다 (`docs/layout/the-pact.md`) |
| `agentic payload [--json] [--agent <name>] [--root <dir>]` | 세션과 에이전트마다 시작 컨텍스트가 무엇으로 이루어졌는지를 바이트로 재고, 토큰은 그 바이트에서 추정한다 (`skills/verify/scripts/payload_meter.py`) |
| `agentic path [--mermaid] [<item>]` | 작업 항목의 실행이 지나온 길을 기록에서 그려, 세션에 묻지 않고도 어디까지 왔고 어떤 질문이 나왔고 무엇을 골랐고 각 단계가 무엇을 했는지 읽게 한다. 라우팅, 프레임, 단계, 라운드, 수정, gate 의 실행, 검수마다 한 단계를 그려 그 기록이 적은 커밋의 순서대로 세우고, `frame/questions.md` 의 질문, 실행의 판단, `frame/design.md` 나 `frame/grounding.md` 를 바꾼 커밋마다 한 단계를 더해 작업 항목의 git 이력에서 그 커밋이 뒤따른 단계 바로 뒤에 세운다. 그래서 검수가 요청한 수리는 그 검수 뒤에 선다. gate 의 실행과 검수는 `gate 1`, `inspection 2` 처럼 제 번호를 달고, 나머지 단계는 그림의 순서대로 1 부터 번호를 받는다. 그래서 pull request 본문의 그림에 있는 단계는 이 명령이 준 번호를 단다. 흐름도에는 각 단계의 번호와 종류만 담고, 그 아래 목록에 단계마다 한 줄만 담는다. 그 줄은 기록의 작성자가 쓴 짧은 형태에서 가져오며, 긴 글을 잘라 만들지 않는다. 라우팅의 답은 한 줄로 이어 붙이고, 설계의 제목, 질문은 `Summary` 칸과 `Status` 칸이 굵게 적은 선택지의 이름이나 `open`, 판단, 단계마다 `Delivers` 칸, 라운드는 심각도마다 지적의 개수, 수정은 닫기의 낱말마다 지적의 번호와 미룬 곳, 보류한 검수의 이유, 그리고 `frame/design.md` 를 바꾼 커밋마다 그 커밋의 제목 대신 프레임 파일에서 커밋이 빈 줄이 아닌 줄을 바꾼 곳의 level-2 제목이 그것이다. 커밋 해시와 개수는 그림에 넣지 않고, 수정 패스가 커밋을 적는 닫기의 `answer:` 줄은 옮기지 않는다. 작성자가 다른 옮긴 글에 적은 해시는 그 글과 함께 남는다. 흐름도에는 라운드와 검수가 낸 답과 `regression:`, `reopens:`, `recurs:` 줄마다 거슬러 가는 선을 더한다. 체크아웃한 이력이 그 작업 항목의 것이 아니면, 이를테면 squash 병합을 담은 브랜치에서는, 단계를 종류의 순서대로 세우고, 질문과 판단을 단계들 뒤에 늘어놓고 stderr 에 그렇다고 적는다. `--mermaid` 는 글 대신 Mermaid 블록으로 흐름도를 찍되 사람과 오케스트레이터, 짓는 쪽, 검사하는 쪽의 갈래로 나누고, 단계가 하나도 없는 갈래는 그리지 않으며, 결정의 통과와 거절을 두 색으로 칠하며, 질문의 번호와 선의 이름에서 글자, 숫자, 빈칸이 아닌 문자는 엔티티 코드로 쓰며, 그 아래에 같은 목록을 둔다. 아무것도 쓰지 않고, 무엇을 읽었든 0 으로 끝난다. 글로만 남은 결정은 그리지 않는다. `regression:` 이 어느 쪽에 맡겨졌는지, 라운드가 끝났는지, `frame/design.md` 나 `frame/grounding.md` 의 줄을 바꾸지 않는 접기, 판단의 근거가 그런 것이다 (`skills/code-review/scripts/run_path.py`) |
| `/agentic:parity-setup` | 이 저장소가 다른 코드베이스를 옮겨 온다고 선언한다 (`skills/parity-setup/SKILL.md`) |
| `/agentic:config` | 이 저장소가 스스로 정한 것, 이를테면 두 언어, 기록이 사는 자리, broad gate 가 돌릴 명령을 담은 `agentory/config.json` 의 키를 모두 보여 주고, 무엇이든 바꾼다 (`skills/config/SKILL.md`) |
| `/agentic:update` | 최신 릴리스를 받고 무엇이 들어 있는지 알려 준다 (`skills/update/SKILL.md`) |

## 한계

- **아무것도 선언하지 않은 세션을 막는 것은 없습니다.**
  `skills/implement/orchestration.md` 를 열지 않은 세션은 플러그인이 없을
  때처럼 편집하고 커밋하며, 사용자가 터미널에서 직접 한 커밋은 이 플러그인의
  코드를 하나도 돌리지 않습니다. pull request 의 검사는 선언한 작업 항목을 판정합니다
  ([`docs/checks/the-routing-check.md`](docs/checks/the-routing-check.md)).
- **`agentic rules --check` 는 적어 둔 테스트가 있다는 것만 증명합니다.** 그
  테스트가 규칙을 확인한다는 뜻은 아닙니다. `check:` 줄이 없는 규칙은 읽지
  않습니다. 정책 문서에서 그런 규칙은 리뷰만 지킵니다. 에이전트 정의와
  계약에는 `check:` 줄이 하나도 없어서, 이 명령은 그 규칙을 하나도 읽지
  않습니다. 그 규칙은 읽는 테스트가 있으면 그 테스트가 지키고, 없으면
  리뷰만 지킵니다 (`skills/settle/rule-changes.md` *A rule has one shape*).
- **`agentic pr-merge` 밖에서 친 머지를 막는 것은 없습니다.** 이 명령은
  `main` 으로 가는 pull request, 검사나 검수가 맞지 않는 pull request, 사용자가
  맡기지 않은 pull request 를 거절합니다. 버전만 옮기는 pull request 는 검사와
  릴리스의 위임을 읽고 검수는 읽지 않습니다. 세션이 `gh pr merge` 를 직접
  치면 그것을 지키는 것은
  [`docs/running/the-run.md`](docs/running/the-run.md) *The run* 의 규칙뿐입니다.
- **broad gate 를 한 번만 돌린다는 것은 에이전트가 따르는 규칙이지, 막는
  장치가 아닙니다.** 회차 도중에 세션이 전체 스위트를 돌려도 막는 것은
  없습니다. 되풀이한 실행은 `trail/gate.md` 에 드러나고, proofer 가 crafter 의
  라벨을 확인합니다.
- **`original:` 줄은 누군가 대조했다는 뜻이지, 잘 대조했다는 뜻이 아닙니다.**
  pull request 검사는 대조가 기록되었는지만 읽으므로, 아무도 대조하지 않은
  곳에 적은 줄도 똑같이 읽힙니다.
- **Windows 는 실제 기계에서 한 번 돌았습니다.** 한국어 cp949 콘솔을 쓰는
  네이티브 Windows 11 트리에서 `PYTHONUTF8=1` 없이 스위트가 통과했습니다.
  플러그인의 훅과 그 `py -3` 폴백은 Windows 에서 돈 적이 없습니다.
- **행동 eval 은 CI 가 아니라 소유자의 계정에서 돕니다.** `evals/behaviour/`
  에는 에이전트 정의를 다시 쓴 것이 출력의 형식을 깨뜨렸는지 잡아내는 스모크
  런의 케이스가 있고, `claude plugin eval` 로 돌립니다. CI 는 그 케이스의
  형식만 봅니다.

## 기여

**풀 리퀘스트는 `main` 이 아니라 `release/next` 브랜치를 기준으로 엽니다.**
작업은 그 릴리스 브랜치 하나에 모이고, `main` 은 릴리스마다 한 번만
움직입니다. 플러그인이 배포하는 파일을 건드린 기여를 `main` 으로 열면, 버전을
올리지 않았다는 이유로 CI 가 막습니다.

게이트를 고치는 변경은 나머지보다 기준이 높습니다. 게이트는 남의 pull
request 나 실행을 진행시킬지 말지를 정하기 때문입니다. 고치기 전에 실패하는
것을 직접 본 테스트, 게이트가 실패할 때 막는 쪽인지 통과시키는 쪽인지에
대한 설명, 그 변경이 사람에게 던지는 질문의 수, 시험하지 못한 플랫폼은
시험하지 못했다고 밝히는 것, 그리고 그 변경으로 걷어 내는 기존 장치나 걷어
낼 것이 없는 이유가 필요합니다.
전부는 [CONTRIBUTING.md](./CONTRIBUTING.md) 의 *What a change to a gate must
carry* 절에 있고, 나머지는 *Opening a pull request* 절에 있습니다.
거기에는 기여에 요구하지 않는 것도 적혀 있습니다. 이 저장소가 스스로에게
적용하는 AICD 프로세스는 기여에 하나도 해당하지 않습니다.

## 언어 정책

기능 파일(스킬, 에이전트, 스크립트)은 영어로만 씁니다. 모델의 컨텍스트에
로드되는 파일이라, 번역본을 따로 두면 원본과 어긋나기 때문입니다. 한국어는
`README.ko.md` 처럼 사람이 읽는 문서에 씁니다. writing-style 스킬 하나는
예외입니다. 언어마다 문장 규칙 절을 따로 담는데, 두 절은 서로의 번역이 아니라 각
언어의 독립된 규범입니다. Claude 가 어느 언어로 답하는지는 사용자 자신의
`CLAUDE.md` 를 따릅니다. AICD 프로세스가 사용자 저장소에 쓰는 커밋, pull
request, 기록의 언어는 그 저장소가 정하며, `agentory/config.json` 의 두 언어 키가 그
답입니다.

## 라이선스

MIT

AICD 라는 이름과 그 옛 이름 IADD, 올빼미 문장, 그 인장 그림은 MIT 라이선스를
따르지 않습니다. 어떤 조건을 따르는지는 [TRADEMARKS.md](TRADEMARKS.md) 에 있습니다.
