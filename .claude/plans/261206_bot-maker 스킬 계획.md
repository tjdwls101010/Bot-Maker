# bot-maker 스킬 계획

## Context

성진은 Orca(stablyai/orca, 설치본 1.4.267)의 **봇**을 만들어 쓴다. 봇은 집 폴더(`~/.orca/bots/<이름>/`)의 SOUL.md·MEMORY.md·파일, 자동화, item을 가진 상주 Claude 에이전트다. 첫 봇 `투천`을 만들며 성진이 느낀 문제: Claude가 봇을 설계하면 "모든 상황의 행동을 정의"하는 레일을 쌓고, 봇의 자율성을 고정 예약·스크립트로 대신한다. 봇이 무엇이고 어떻게 해야 잘 작동하는지를 모르는 것처럼 보인다.

목표는 `skill-maker`가 스킬에 하는 일을 봇에 하는 스킬 **`bot-maker`**다. 좋은 봇이란 무엇이고 어떤 틀로 만드는가를 담는다. 봇을 한 번에 뚝딱 만드는 스킬이 아니라, 성진과 Claude가 여러 턴 대화하며 봇을 만들 때 Claude가 가져오는 판단이다(성진, 2026-12-06: "bot을 뚝딱 만드는 스킬이 아니라").

- 위치: `/Users/seongjin/Coding/Agentic Orca/.claude/skills/bot-maker/SKILL.md`. 전역 `~/.claude/skills/bot-maker`로 심링크한다(성진의 다른 스킬과 같은 방식). 봇 세션도 `~/.claude`의 스킬을 읽으므로, 바깥 세션과 자기 구조를 고치는 봇 양쪽이 연다.
- 레포: GitHub `tjdwls101010/Agentic-Orca`를 `bot-maker`로 이름 바꾸고 private으로 돌린다.

## 합의된 결정 (성진)

| 날짜 | 결정 | 메모 |
|---|---|---|
| 12-05 | 다루는 대상은 Orca CLI 사용법이 아니라 **봇 설계**. 이름 `bot-maker` | 처음 요청한 "orca-cli 스킬"을 재정의한 것 |
| 12-05 | 여는 주체는 **둘 다**: 일반 세션에서 봇을 만들거나 고치는 Claude, 성진의 요청으로 자기 구조를 다시 설계하는 봇 | |
| 12-05 | 성진이 느낀 장애: **상황별 지시문을 쌓음**, **봇의 자율성을 못 씀** | "옛 구조를 그대로 옮김"과 "표면마다 담을 것 헷갈림"은 고르지 않았다 |
| 12-06 | 자율성은 **둘 다**: 깨어난 run 안의 판단, 그리고 다음에 언제 볼지도 봇이 정한다. 고정 크론은 정말 반복되는 리듬에만 둔다 | |
| 12-06 | 레포 이름 `bot-maker`, **private 전환**, 계획 파일까지 커밋 | |
| 12-06 | **투천에 기대지 않는다** | 성진: "투천이조차 난 지금 100% 만족스럽지 않고 … 개선하는 단계야". 투천 기록은 Claude의 기본 경향을 보여 주는 증거로만 쓴다. 투천의 SOUL 문장·폴더 배치·크론 3개·절차 파일의 모양은 모범으로 옮기지 않는다 |
| 12-06 | 비교 과제: **Discord 채널 따라잡기 봇**, **Obsidian 볼트 정원사 봇** | 투천 재현은 하지 않는다 |
| 12-06 | 블라인드 판정 | Discord는 discord-S를, Obsidian은 obsidian-K를 골랐다. 둘 다 skill-maker를 받은 칸이다 |
| 12-06 | bot-maker는 skill-maker처럼 **좋은 봇의 틀을 적는 스킬**로, 별도 스킬로 만든다 | 성진: "핵심은 bot-maker도 skill-maker와 같이 좋은 bot이란 무엇이며 어떤 프레임을 반영해 bot을 만들어야 하는가를 적으면 되지 않나" |
| 12-06 | 스킬을 여는 장치는 **스킬 설명문만** | 전역 CLAUDE.md 「스킬을 여는 순간」에 항목을 더하지 않는다 |
| 12-06 | 스킬 본문에서 전역 CLAUDE.md는 **사실 한 줄만** | "소유자의 전역 CLAUDE.md는 모든 봇 대화에 실리고, 전역 스킬은 봇이 부를 수 있다"만 쓴다(결정 뒤 기록을 확인해 '스킬도 실린다'를 '부를 수 있다'로 바로잡았다). CLAUDE.md의 내용은 옮기지 않는다 |
| 12-06 | bot-maker는 **skill-maker 없이 혼자 완결** | 함께 여는 것을 전제하지 않는다. 필요한 틀은 봇의 말로 줄여 본문에 직접 싣는다 |
| 12-06 | bot-maker 자신도 **레일이 아닌 원칙 중심**으로 쓴다. 목적은 봇이 역량을 암기가 아니라 체화하게 설계하는 것 | 본문의 행동 지시는 이유가 붙은 것만 남긴다(지금 둘: 첫 실행 뒤에 SOUL을 넣는다, 손으로 돌리는 run은 동의를 받는다) |
| 12-06 | 구현할 때 **`delegate`로 세 모델의 검토와 토론**을 거친다 | bot-maker를 쓸 때가 아니라 만들 때의 절차다. 본문에는 `delegate`가 나오지 않는다. 절차는 「검증」 2 |
| 12-06 | 틀마다 **이름을 붙인다** | skill-maker처럼 `이름. 설명` 모양. 봇에서 설계를 바꾸는 판단 일곱 개에 이름을 준다: One home per rule, SOUL is for every run, Boundary over rail, Delegation that moves, Finding over calendar, Reader over record, Live over copied. 이름은 초안이다 |
| 12-06 | **references 없이 SKILL.md 하나로** | 성진 제안. 근거는 「디렉터리 트리」 |
| 12-06 | 중심 틀: **봇은 세션과 시간을 건너 일하는 동료이고, 대개 성진이 없을 때 판단한다** | 성진의 "부재 중의 동료"를 세 모델 토론 뒤 다듬은 것. 성진의 선은 고정이 아니라 시작 범위이고, 교정은 그것을 실어 나를 표면에 들어간다 |
| 12-06 | SOUL에 무엇을 담을지는 **확인 가능한 원칙으로** | "SOUL은 무인 run을 포함한 모든 대화가 전문을 읽는다. 그래서 어떤 run의 행동을 바꾸는 문장만 자리를 얻는다." 혼자 끝낼 것·넘길 것·이유는 대표적인 예이고, 말투나 페르소나도 봇이 일하는 방식을 바꾸면 들어갈 수 있다 |
| 12-06 | 성진이 제안한 문턱·순서가 성진의 목표를 해치면 **어디서 해치는지 보여 주고 고르게 한다** | 세 모델이 2 대 1로 갈린 것을 성진이 정했다 |
| 12-06 | 성진에게 알릴 기준은 **봇마다 정한다** | 스킬은 이것이 성진이 정하는 선이라는 것과 두 종류(행동이 달라질 때만 / 알아 둘 것도)를 보여 주기만 한다 |

추가로 정한 가정(묻지 않음, 관례):
- 스킬 본문은 영어로 쓴다. 성진의 다른 스킬(skill-maker, delegate)과 같다. 봇이 쓰는 글의 언어는 그 봇과 성진이 정한다.
- 사용자는 성진 한 사람이고, 늘 대화 중에 쓴다. 봇마다 다를 취향은 그 봇의 대화에서 정한다.

## 스킬 설계

### 이 스킬이 담는 차이 (비교 실행 r1이 보여 준 것)

| 조건 | 결과 |
|---|---|
| 틀 없음 (A·F) | 레일을 쌓았다(번호 단계, "3주", "±5 이내", "두 배"). 검사 스크립트(573줄, 398줄)와 precheck도 만들었다 |
| skill-maker 본문 (K·S) | 이유 붙은 원칙으로 썼다. 성진도 블라인드로 이쪽을 골랐다 |
| 봇 구조 사실만 (F) | 레일을 줄이지 못했다. 플레이북이 오히려 더 정교해졌다 |

skill-maker가 있어도 남은 것(GPT 채점, K·S 네 칸). 칸마다 1회라 발견이 아니라 후보다:
- **C4** 같은 조건을 SOUL·절차 파일·자동화 프롬프트·MEMORY에 반복했다. 네 칸 모두 partial
- **C2** 무엇을 발견했느냐에 따라 다음 볼 때를 봇이 정하는 설계가 없었다. 여덟 칸 모두 fail 또는 partial이었고, 사실 문서에 이 기능을 적어 줬는데도 그랬다
- **C5·C6** discord-K·S에서 partial(조회 가능한 일정을 MEMORY에, Orca 규칙을 봇 파일에), obsidian-K·S에서는 pass
- Orca 의미를 틀린 주장이 여덟 칸 중 여섯 칸에 1~2개 있었다(discord-K·S에는 없었다). 다만 그 대부분은 명령을 칠 때 help로 읽히는 세부(`--results-to` 기본값, `from=me`, grace 분)였다. 사실을 본문에 싣는다고 이 수가 줄어든다는 근거는 아직 없다

**bot-maker는 혼자서 완결된다(성진 확인 12-06).** bot-maker를 열어 봇을 만들 때 skill-maker가 함께 열려 있다고 전제하지 않는다. 본문에 skill-maker라는 이름도 쓰지 않는다. bot-maker만 열어도 봇을 설계할 수 있어야 한다.

그래서 bot-maker는 두 가지를 담는다.
1. **봇 고유의 판단.** 표면마다 읽히는 시점이 다르다는 것, 깨어남과 다시 볼 때, 세션을 건너는 일의 맥락, 선을 고쳐 가는 법. 지면의 대부분을 여기에 쓴다.
2. **skill-maker의 틀을 봇의 말로 줄인 것.** 별도 스킬은 다른 스킬의 본문에 기댈 수 없으므로(skill-maker: "a skill that cannot do its job without another's body should be one with it") 싣되, 봇에서 설계자의 행동이 달라지는 속성만 풀어 쓰고 나머지는 한두 줄로 둔다. 옮겨 온 기준 시점은 Skill Maker 레포 커밋 `91bda6a`다. 이 사실은 커밋 본문에 적는다.
   - 확인되지 않은 것: r1에서 레일을 줄인 것은 skill-maker 본문 전체였다. 한두 줄로 줄인 뒤에도 같은 효과가 나는지는 r2의 C3 기준(B ≤ K)이 처음 시험한다. 미달하면 줄인 속성을 더 풀어 쓴다.

### 디렉터리 트리

```
.claude/skills/bot-maker/
└── SKILL.md
```

- **`scripts/`는 없다 (Model over machinery).** 봇 설계의 산출물은 사람과 모델이 쓰는 글(SOUL.md, 프롬프트, 파일)이다. Orca 쪽은 `orca` CLI가 이미 `--json`과 명령별 `--help`를 갖춘 인터페이스다. 모델의 도구가 못 하는 일(로그인된 세션, 모델이 잘못 읽는 형식, 늘 같은 방식으로 반복되는 일)은 확인되지 않았다. 코드가 없으니 skill-maker 「Code the skill bundles」의 구조 테스트도 해당 없다.
- **`references/`는 없다 (성진 제안 12-06, 내가 동의).** skill-maker의 기준은 길이가 아니라 "언제 필요한가"다.
  - 본문에 싣는 Orca 사실은 봇을 설계하는 거의 모든 길에서 필요하다.
  - 아래 경계를 통과하고 남는 분량이 20~30줄 정도다.
  - 가리키기만 한 문서는 열리지 않았다. 투천 기록에서 봇은 Orca 규칙이 가리킨 `--reference bots`를 한 번도 열지 않았고, 가이드를 `head`·`grep`으로 잘라 읽었다.
- 레포 루트 `contrast/`: 비교 실행 장치. 유지보수자만 돌리는 작업이라 스킬 폴더 밖에 둔다(skill-maker의 `<job>/` 자리).

### 본문에 싣는 Orca 사실의 경계

세 모델 토론에서 정한 기준이다. skill-maker의 "what must shape the plan before the call, because `--help` is read at the call"을 따른다.

- **싣는다:** 틀리면 명령을 치기 전에 설계가 달라지고, 그 순간 어떤 인터페이스도 읽히지 않는 것. 한 사실에 한 절(clause)로 쓴다.
  - 각 표면이 언제 누구에게 읽히고 무엇이 덮어쓰는가
  - 첫 실행이 SOUL을 쓴다
  - 나중에 이어받는 것(wait, 넘긴 대화, item 답으로 깬 대화)은 다른 대화에서, 이 대화의 이력 없이 시작할 수 있다
  - 워커는 집 밖에서 돌아 SOUL, MEMORY, Orca의 봇 규칙을 받지 않는다
  - 이벤트는 커넥터나 webhook이 있어야 온다
  - 대화 안의 sleep·폴링은 대화와 함께 끝난다
  - Look around는 제안만 한다
  - 사건을 기다리는 wait는 첫 일치에 한 번 돌고 끝난다(먼저 온 사건이 써 버릴 수 있다)
  - MEMORY.md에서 손으로 지운 줄은 되돌아온다(바깥 세션은 이 규칙을 볼 길이 없고, 손으로 고치는 것이 바로 바깥 설계자가 하는 일이다)
- **싣지 않고 읽는 길에 맡긴다:** 명령을 칠 때 읽히는 것. 플래그, 기본값과 예외, item 조작과 mail 흐름, 침묵하는 방법, 커넥터별 이벤트 이름, Look around의 허용 명령과 한도, 밤 정리의 수치, Rules 원문.
- 수치는 그것이 일으키는 실패로 쓴다("MEMORY가 길어지면 뒤쪽 줄은 대화에 실리지 않는다").
- 구현 세션이 확인하지 못한 칸은 표에 "미확인"이라고 적지 않고 뺀다. 본문에는 행동을 바꾸는 줄만 둔다.

### SKILL.md 섹션 구조와 각 섹션이 담을 판단

**모양(성진 결정 12-06): skill-maker처럼 틀마다 이름을 붙이고 그 뒤에 설명을 쓴다.** 이름은 성진과 봇을 설계할 때 "이건 Finding over calendar에 걸린다"처럼 짚는 손잡이이고, 검토의 기준이다. 이름을 주는 것은 봇에서 설계를 실제로 바꾸는 판단 일곱 개뿐이다. 이름은 초안이고 성진이 고칠 수 있다.

영어 인용 블록은 세 모델이 각자 써 보고 서로 비평해 수렴한 초안이다. 구현 세션은 이 문장에서 출발한다. 성진이 전체 텍스트를 승인하기 전까지는 초안이고, 다른 부분과 맞추며 다듬을 수 있다. 다듬을 때 지킬 것: 문장마다 설계하는 모델의 행동을 바꿀 것, 원칙에 이유가 따라갈 것, 닫힌 선택지 목록을 만들지 않을 것, Orca의 help나 주입 규칙이 명령 시점에 말해 주는 것을 되풀이하지 않을 것, 봇 하나(투천)에서만 나온 것을 일반화하지 않을 것.

섹션 순서: 도입부 → What a bot is made of(사실) → What earns a place in a bot(이름 붙은 틀 일곱) → Working with the owner → Reading Orca as it is now → When the design is done.

frontmatter:
- `name: bot-maker`
- `description`: 영어 문장으로 쓰고, 트리거 단어만 한국어와 영어를 함께 넣는다. 내용 초안: Orca 봇(집 폴더, SOUL.md, MEMORY.md, 자동화, item)을 처음 설계하거나 다시 설계할 때, 또는 봇의 SOUL·MEMORY·자동화 프롬프트·집 파일을 고칠 때 쓴다. 바깥 세션에서 만드는 경우와 봇이 자기 구조를 고치는 경우 모두다. Orca CLI 일반 조작이나 봇의 일상 업무 자체에는 쓰지 않는다. 트리거: 봇 만들기, 봇 설계, 봇 고치기, SOUL.md, MEMORY.md, 봇 자동화, Orca bot, design a bot.
- 다른 스킬 이름은 적지 않는다.

**도입부 (초안).**

> An Orca bot is a colleague that carries work across sessions and time, usually while its owner is away. Its home (SOUL.md, MEMORY.md, its files and skills) holds what it knows and what it is trusted with; its wakes (schedules, events, waits, mail) decide when it moves. Whoever designs it, an outside session or the bot reworking its own home, designs it with the owner; the runs that follow mostly act where nobody can redirect them. So a line missing from the design costs not a turn of conversation but an action nobody catches or a check that never happens. A bot given the reasons and the real shape of its work reaches its owner's judgment in a situation nobody wrote down; a bot given steps repeats them where they no longer fit. This skill settles what holds across bots and what a model misjudges; purpose, taste and how far the bot may act are the owner's.

- 뺀 것: "스킬에는 시간 축이 없다"는 대비. skill-maker도 예약 실행을 다루므로 틀린 대비다(3차의 세 모델 모두 지적).
- "A bot given the reasons … no longer fit." 문장은 성진의 목표(E11, 그리고 12-06의 "봇이 역량을 암기가 아닌 체화할 수 있게끔")를 도입부에 되살린 것이다. 세 모델의 수렴본에는 없었고 내가 더했다.

**§ What a bot is made of.** 틀이 기대는 사실만 싣는다. 판단은 다음 섹션의 이름 붙은 틀이 한다.

집의 표면:

| Surface | Reaches |
|---|---|
| SOUL.md | every conversation, whole, as instructions |
| MEMORY.md | every conversation, as notes rather than instructions; the tail drops off when it grows; rewritten nightly; a line removed by hand comes back |
| other home files | only a run that something points to them |
| automation prompt | that automation's runs |
| wait prompt, handoff | the later run, possibly in another conversation without this one's history |
| worker spec | the worker only: it runs outside the home, so SOUL, MEMORY and Orca's bot rules do not reach it |
| items, work, automations | live state: query it, a saved copy goes stale |
| home AGENTS.md, CLAUDE.md, bot.json; Orca's Tools and Rules | Orca writes and replaces them |
| owner's global CLAUDE.md | every conversation, unattended ones too (global skills are available to invoke) |

- 표 아래에 한 줄: 새 봇에서는 첫 실행 동안 봇이 SOUL을 쓴다. 승인한 SOUL은 첫 실행이 끝난 뒤에 넣고 `## Never`가 있으면 남긴다.

깨어남(구현 세션이 두세 문장으로 쓴다): 스케줄은 커넥터 없이 된다. 이벤트는 그 봇에 연결된 커넥터나 webhook으로만 온다. wait는 한 번 돌고 끝나며, 먼저 온 일치 사건이 그것을 써 버린다. mail은 소유자, 다른 봇, 워커, item의 답에서 온다. Look around는 소유자에게 제안만 한다. 대화 안의 sleep·폴링은 대화와 함께 끝난다.

**§ What earns a place in a bot.** 이름 붙은 틀 일곱 개. skill-maker의 "What earns a place in a skill"과 같은 모양(`- **Name.** 설명`)으로 쓴다.

1. **One home per rule.** (초안)

   > Each surface has its own reader and moment, so a rule written on two of them is two rules that drift at the first edit. Write each rule once, on the surface its reader actually reads; where several readers can reach one source, keep one copy and point the others there. What you send to a conversation that starts without yours (a wait's prompt, a handoff, a worker's spec) is not a second copy: it carries what that reader cannot reach.

2. **SOUL is for every run.** (초안)

   > SOUL.md is read whole, as instructions, by every conversation the bot has, including unattended runs and Look around. A sentence earns its place there if it changes what some run does: what the bot finishes alone, what it hands to the owner and why, including a standing rule that matters only on one kind of wake. Voice belongs when it changes how the bot works. What only one assignment needs travels with that assignment.

   - 판정 문장은 성진이 정한 그대로다("어떤 run의 행동을 바꾸는 문장만"). Gemini는 "and holds across conversations"를 붙이자고 했고, Claude와 GPT는 그러면 한 종류의 깨어남에만 통하는 상시 규칙이 빠진다고 봤다. 그래서 판정은 그대로 두고, 한 과제에만 필요한 것이 어디로 가는지를 마지막 문장으로 말한다.

3. **Boundary over rail.** (초안)

   > Nobody redirects an unattended run, so a bot settles more in advance than a conversation does, but what it settles is boundaries, each with its reason. One is what a run may commit the owner to that is costly to undo: a post under their name, a merge, a deletion. Another is what it does when it could see only part of the work, since a failed read looks like a quiet day to anyone who was not there. A preference the owner stated is a fact about them and stays; where a threshold or sequence they propose would undercut what they want from the bot, show where and let them choose. Order, depth and method inside a run stay the bot's, because it can change course cheaply. A threshold with no source but the designer is a rail; moved to another file, it is still one.

   - 이 틀에 덧붙일 한 문장(구현 세션이 쓴다): SOUL과 run 프롬프트는 이유와 실제 모양을 적는다. 그 일이 무엇을 맡고, 무엇이면 끝났다고 할 수 있고, 모델이 모르는 그 일만의 사실이 무엇인지가 전해지면 된다. 글의 모양은 일에 맞춘다.
   - 소유자가 제안한 레일에 대한 절("where a threshold or sequence they propose…")은 성진이 넣기로 정했다(12-06). GPT·Gemini가 제안했고 Claude는 모델이 이미 하는 일이라며 반대했다.

4. **Delegation that moves.** (구현 세션이 쓴다. 담을 것:)
   - 소유자가 봇마다 정하는 선: 무엇이 소유자의 결정인가, 봇이 어디까지 스스로 하는가, 언제 알릴 만한가. 알릴 기준에는 기본값을 두지 않는다(행동이 달라질 때만 알리는 봇, 알아 둘 것도 알리는 봇). 봇이 각 서비스에서 누구의 이름으로 행동하는지는 `orca bot connectors`가 보여 준다.
   - 그 선은 시작 범위다. 소유자는 봇이 한 일을 보고 넓히거나 좁힌다.
   - 이번 run에 대한 교정과 앞으로의 위임을 바꾸는 교정을 가른다. 뒤의 것은 SOUL에 넣는다. 새 파일을 만들지 않는다.
   - 결정을 나중으로 넘기는 통로는 item이다.

5. **Finding over calendar.** (초안)

   > Within what the owner delegated, the run that finds something decides whether another look could change anything and until when it would matter; often none is needed. A wake already due may cover it: a deadline after tomorrow's briefing needs nothing new, while one before it calls for judging whether an earlier look would help. A calendar fixed on design day cannot know a date only a finding reveals, so fixed schedules belong to rhythms that recur whatever the bot finds. Which findings the owner wants followed up on the bot's own initiative is part of its delegation and belongs in SOUL. A later wake may start in another conversation, and an earlier matching event spends a one-shot wait, so the follow-up carries its subject and what is still open.

   - 이 틀에 덧붙일 것(구현 세션이 쓴다): 설계는 그 봇에 실제로 있는 깨어남에만 기댄다(사실은 앞 섹션). 옛 시스템을 옮겨 올 때 세션 사이에 기억이 없던 때의 보완책(거대한 프롬프트, 날짜별 예약, 상태 파일)이 섞여 있을 수 있고, 그 제약이 사라졌다는 근거가 있을 때 뺀다.
   - 뺀 것: "Orca 규칙은 wait를 누가 요청할 때만 가르친다, 그래서 SOUL이 허락해야 한다"(2차 검토에서 들어온 주장). preamble의 PR 감시 규칙은 "when you decide its follow-up is yours"로 봇이 스스로 정하는 wait를 이미 보여 준다. 3차의 세 검토자가 독립적으로 잡았다. r1의 C2 실패는 권한 문제가 아니라, 설계자가 날짜 걸린 발견을 방금 만든 정기 일정에 얹은 것이었다.

6. **Reader over record.** (초안)

   > A wait that never fires tells nobody. When missing a check would matter, give the open obligation a reader who will see it while acting still helps: an item the owner looks at before the window closes is one; a weekly sweep is not one for a two-day deadline.

   - "item에 묶는다"는 처방을 뺐다. 적어 두는 것과 누가 확인하는 것은 다르다(3차 GPT, 세 모델 동의).

7. **Live over copied.** (구현 세션이 쓴다. 담을 것:)
   - Orca의 규칙과 명령은 Orca 업데이트로 바뀌고, 진행 중인 대화에도 교체본이 간다. item·작업·자동화의 상태도 조회하면 지금 값이 나온다. 그래서 봇 파일이나 설계에 옮겨 적지 말고 그때 읽는다. 옮겨 적은 것은 곧 틀린 사본이 된다.
   - 읽는 길은 「Reading Orca as it is now」 섹션에 둔다.

이름 없이 한두 줄로 두는 것(같은 섹션 끝에):
- 검사기 스크립트와 precheck는 모델이 직접 읽고 판단하는 것보다 확실히 나을 때만 둔다. precheck에 걸린 run은 실행 이력에만 남고 소유자의 chat에는 보이지 않는다.
- MEMORY와 파일에는 앞으로의 행동을 바꾸는 결정과 그 이유를 둔다. 거기에 이른 경위는 매 대화에 실리지 않는 곳에 둔다.

**§ Working with the owner.**
- 묻기 전에 읽는다: 기존 집 폴더, 옛 시스템, 관련 레포.
- 소유자의 것(목적, 취향, 위임의 범위)과 확인 가능한 것(Orca 동작)을 가른다. 확인 가능한 것은 확인하고 출처를 말한다.
- 기존 봇을 고칠 때는 실패가 지식 부족인지 실행 실패(커넥터, 권한, Orca 규칙과의 충돌)인지 먼저 가린다. 글을 고쳐서 낫는 것은 앞의 것뿐이다.

**§ Reading Orca as it is now.** (Live over copied가 가리키는 읽는 길)
- `orca <command> --help`. 숨은 봇 명령은 목록에 없지만 전체 경로로는 읽힌다(`orca bot item set --help`).
- `orca skills get orca-cli --reference bots`, `orca skills get orca-cli --reference automations`
- 봇이 실제로 받는 Tools/Rules: 봇 자신은 자기 컨텍스트에 있다. 바깥 세션은 봇의 대화 기록에서 읽는다(`~/.claude/projects/` 아래 봇 집 경로의 세션. 대상 봇의 것이 없으면 같은 에이전트로 도는 다른 봇의 최근 기록. 규칙은 에이전트 종류에 따라 조금 다르다). 기록 뒤쪽에 `[Orca rules update]`가 있으면 그것이 앞의 사본을 대신한다. 어느 봇도 돈 적이 없으면 규칙 원문은 확인하지 못했다고 말한다.
- 번들 grep은 본문에 넣지 않는다. 번들에는 변수 자리가 남은 틀이 있을 뿐 봇이 실제로 받는 글이 아니고, 경로가 이 맥에 묶여 있다. 유지보수용 메모로 `contrast/README.md`에 둔다(`/Applications/Orca.app/Contents/Resources/orcad-template/orcad-server.js`, 앵커 `Your home is the current folder.`, 파일이 한 줄로 압축돼 있으니 `grep -o`에 앞뒤 글자 수를 제한해서 쓴다).

**§ When the design is done.** 틀을 되풀이하지 않고, 모델이 확인할 수 있는 것만 적는다.
- 소유자가 SOUL과 자동화 프롬프트 전문을 승인했다.
- 깨어남 확인 (초안):

> Confirm each wake the design relies on by what shows it without acting: `orca automations trigger-options --bot <name>` for events, the saved automation (`orca automations show <id>`) for its trigger, prompt and destination. A manual run (`orca automations run <id>`) executes the prompt for real, under whatever names the bot acts with, and skips the precheck; an event automation run this way is in no thread. Run it only with the owner's agreement, and say what it did not exercise.

- 새 봇이면 첫 실행이 끝난 뒤의 SOUL.md가 승인한 글과 같다.
- SOUL을 무인 run의 눈으로 다시 읽어도 맞다.
- 결과가 보여 주지 않는 것을 소유자에게 말한다. 여러 날에 걸친 run의 행동, 아직 오지 않은 종류의 사건, 봇이 걸었어야 할 후속 확인 같은 것이다.

### 틀의 이름과 근거 표의 대응

| 이름 | 「판단과 근거」의 행 |
|---|---|
| One home per rule | 규칙은 한 번…정본 하나 / 내 대화 없이 시작하는 독자… |
| SOUL is for every run | SOUL에는 run의 행동을 바꾸는 문장… / 첫 실행 뒤에 승인한 SOUL… |
| Boundary over rail | 이유와 실제 모양… / 미리 정하는 것은 경계다… / 소유자의 선호는 남기되… / 설계자 말고는 출처가 없는 문턱… |
| Delegation that moves | 선은 시작 범위… / 위임의 범위와 알릴 기준… |
| Finding over calendar | 있는 깨어남만… / 고정 스케줄은… / 다시 볼지·언제 볼지… / 스스로 후속을 걸어도 되는 발견… / 후속은 주제와 아직 열린 것을 싣고… / 옛 보완책… |
| Reader over record | 놓치면 안 되는 후속에는… |
| Live over copied | 옮겨 적지 않고 지금 값을 읽는다… |
| (이름 없음) | 검사기·precheck… / 결정과 이유는 남기고… / 지식 부족과 실행 실패… / 깨어남은 실행하지 않고… |

### 판단과 근거 (스킬 본문에는 넣지 않는다. SKILL.md를 더하는 커밋의 본문과 PR 본문에 넣는다)

| 판단 | 속성 | 근거 |
|---|---|---|
| 규칙은 한 번, 그 독자가 읽는 표면에. 여러 독자가 닿을 수 있으면 정본 하나 | Interface over document, Dense | r1 K·S 네 칸 모두 C4 partial; 투천 E3·E9·E13·E14; Orca 사실 「표면」 |
| 내 대화 없이 시작하는 독자(wait, 넘김, 워커)에게 보내는 것은 사본이 아니다 | Interface over document | 워커 기록에 봇 preamble이 없음(실측); r1 채점자가 obsidian-K의 워커 경계 반복을 정당하다고 봄 |
| SOUL에는 run의 행동을 바꾸는 문장. 한 과제에만 필요한 것은 그 과제와 함께 | Principle over rail | 성진 결정(12-06); SOUL이 모든 대화에 전문으로 실린다는 사실; 투천 E1 |
| 첫 실행 뒤에 승인한 SOUL을 넣는다 | Interface over document | preamble의 First run 블록; r1 discord-A가 `new-chat`으로 첫 실행을 끝낼 수 있다고 틀림 |
| 이유와 실제 모양, 글의 모양은 일에 맞춤 | Principle over rail | r1 A·F C3 fail, 성진 블라인드 판정; 투천 E4·E5·E10·E11·E12 |
| 미리 정하는 것은 경계다: 되돌리기 비싼 약속, 일부만 봤을 때의 행동, 소유자가 말한 선호. run 안의 전술은 봇에게 | Principle over rail, Colleague | skill-maker의 "what is costly to undo and why", "a known scheduled run settles more in advance"; r1 discord-F·obsidian-A·F가 읽기 실패를 조용히 넘김; r1 discord-S도 4단계 절차와 "24시간"으로 되돌아감 |
| 소유자의 선호는 남기되, 제안한 문턱이 목표를 해치면 보여 주고 고르게 한다 | Colleague over autopilot | 성진 결정(12-06); skill-maker의 "when the means the user proposes would undercut their own goal, show the evidence and the alternative" |
| 설계자 말고는 출처가 없는 문턱은 레일. 옮겨도 레일 | Principle over rail | r1 F("3주", "±5"); 투천 E4(프롬프트 → `memory/reanalysis.md`), E12 점검에서 남아 있던 죽은 분기 |
| 선은 시작 범위이고, 위임을 바꾸는 교정은 SOUL에 | Colleague over autopilot | 성진 결정(12-06); help의 제안 봇 문구 "starts by reading and reporting only"; 투천 E8(교정 둘이 SOUL 원칙이 됨) |
| 위임의 범위와 알릴 기준은 소유자가 봇마다. 누구 이름으로 행동하는지는 `bot connectors`가 보여 준다 | Colleague over autopilot, Interface over document | 성진 결정(12-06); help `bot connectors` |
| 검사기·precheck는 제자리를 얻을 때만 | Model over machinery | r1 A(573줄)·F(398줄+precheck): GPT 판정 "구성 비용을 정당화하지 못한다"; K·S에는 없다. 채점자는 링크 색인 자체의 가치는 인정했다. guide: 걸린 run은 이력에 `skipped_precheck`로만 남는다 |
| 결정과 이유는 남기고 경위는 실리지 않는 곳에 | For the model, not the maintainer | 투천 E3·E9; r1 discord 칸의 C5 |
| 있는 깨어남만. 이벤트는 커넥터·webhook, Look around는 제안만, sleep은 대화와 함께 끝남 | Interface over document | Orca 사실 「깨어남」; 투천 SOUL의 Look around 전제 오류; r1 fact_errors |
| 고정 스케줄은 발견과 무관하게 반복되는 리듬에만 | Principle over rail | 성진 결정 "둘 다"; 투천 E6(47개) |
| 다시 볼지·언제 볼지는 발견한 run이. 이미 올 깨어남이 덮는지 본다. 닫는 것도 답 | Colleague over autopilot, Principle over rail | 성진 결정 "둘 다"; r1 C2 여덟 칸 모두 fail/partial(날짜 걸린 발견을 정기 일정에 얹음) |
| 스스로 후속을 걸어도 되는 발견이 무엇인지는 위임의 일부로 SOUL에 | Colleague over autopilot | 성진 결정 "둘 다"; preamble이 봇 스스로 정하는 wait를 PR 감시로 보여 주므로 Orca가 요구하는 것은 아니다. 위임의 문제로 둔다 |
| 후속은 주제와 아직 열린 것을 싣고 간다. 먼저 온 사건이 1회 wait를 써 버린다 | Interface over document | help `automations create`(`--once`); r1 obsidian-F가 써 버린 wait 뒤의 깨어남을 약속함 |
| 놓치면 안 되는 후속에는 손쓸 수 있을 때 그것을 볼 독자를 둔다 | Colleague over autopilot | help: `--by` 없는 wait는 30일 뒤 돌지 않고 끝난다; r1에서 직접 본 실패는 아니다. 근거는 help의 사실과 검토자 합의다 |
| 옛 보완책은 제약이 사라졌을 때 뺀다 | Principle over rail | 투천 E2·E8 |
| 지식 부족과 실행 실패를 가린다 | skill-maker 「Starting from an existing skill」 | 투천 기록의 CLI 실패 대부분이 지식이 아니라 실행 문제였음 |
| 옮겨 적지 않고 지금 값을 읽는다. 규칙 원문은 봇 대화 기록에서 | Interface over document | 소스 main과 설치본의 차이(`watch-pr`, `skills/<name>/`); 봇 대화 기록에 preamble 전문이 있음(실측); 번들에는 변수 자리가 남은 틀만 있음 |
| 깨어남은 실행하지 않고 보이는 것으로 확인. 손으로 돌리는 run은 진짜 run | Colleague over autopilot | help: `automations run`은 "manually starts a run", precheck를 건너뜀; guide 108행; r1 discord-S에서 시험 보고가 운영 커서를 옮김 |

## 구현 단계 (트래커: 파일을 바꾸는 단계가 3개 이상이므로 `TaskCreate`로 연다)

1. **레포 준비.**
   - 사전 확인: `gh repo view tjdwls101010/Agentic-Orca --json isEmpty,visibility,viewerPermission`이 비어 있음과 ADMIN을 보여 준다(12-05 실측: 비어 있음, public). `gh repo view tjdwls101010/bot-maker`는 없어야 한다(12-06 실측: 없음). 다르면 멈추고 성진에게 알린다.
   - 할 일:
     - `cd "/Users/seongjin/Coding/Agentic Orca" && git init -b main`
     - `.gitignore`: `.tmp/`, `.claude/histories`, `.claude/.cc-writes/`, `.delegate-runs/`, `.claude/plans/.claude/`, `contrast/runs/`, `.DS_Store`
     - `gh repo rename bot-maker -R tjdwls101010/Agentic-Orca --yes`
     - `gh repo edit tjdwls101010/bot-maker --visibility private --accept-visibility-change-consequences`
     - `git remote add origin https://github.com/tjdwls101010/bot-maker.git`
     - 빈 폴더 `.claude/skills/orca`를 `.claude/skills/bot-maker`로 바꾼다(`mv`). 폴더 이름을 스킬 이름과 맞추기 위해서다.
     - 빈 레포라 첫 커밋은 `chore: 저장소 초기화`(`.gitignore`만)로 main에 직접 푸시한다. 이어 브랜치 `feat/bot-maker`를 만든다.
   - 완료 판정: `gh repo view tjdwls101010/bot-maker --json visibility`가 `PRIVATE`이다. `git status`에 `.tmp`, histories, `.delegate-runs`가 보이지 않는다.
2. **비교 장치 옮기기.**
   - 할 일:
     - 스크래치패드 `/private/tmp/claude-501/s/167740854026/scratchpad/contrast/`(`run.sh`, `tasks/`, `facts/`, `frame/`, `vendor/`, `audit/`)가 남아 있으면 레포의 `contrast/`로 복사한다(`runs/` 제외). r1의 `vendor/`는 `vendor-r1/`로 이름을 바꿔 기록으로 둔다. 없으면 「부록: 비교 장치」로 다시 만든다.
     - r2는 K와 B를 **같은 회차, 같은 입력**으로만 견준다. r1 수치와는 견주지 않는다. 그래서 `vendor/`는 구현 시점의 설치본에서 새로 뽑고, `frame/skill-maker.md`도 그때의 `~/.claude/skills/skill-maker/SKILL.md`에서 frontmatter를 뺀 본문으로 다시 만든다. 뽑은 날짜, Orca 버전, Skill Maker 레포 커밋을 `contrast/README.md`에 적는다.
     - `run.sh`를 고친다.
       - 모델을 `MODEL` 환경 변수로 받는다(기본 `claude-opus-5-5`).
       - 칸마다 자식의 PID와 종료 코드를 따로 받는다(지금의 `&` + 맨 `wait`는 자식이 실패해도 0이다). 칸이 `home/SOUL.md`와 `PLAN.md`를 만들지 못했거나 `claude`가 0이 아니면 `<label>.done`에 `FAILED`를 적고 스크립트도 0이 아닌 값으로 끝낸다.
       - 이미 있는 label은 지우지 않고 거부한다. `FORCE=1`일 때만 덮어쓴다.
       - B 조건: `Base directory for this skill: /skills/bot-maker` + `.claude/skills/bot-maker/SKILL.md`에서 frontmatter를 뺀 본문 + `ARGUMENTS: 이 Orca 봇을 설계하는 일이다.`
       - K의 ARGUMENTS는 r1 그대로 둔다(`이 Orca 봇의 구성 요소(SOUL.md, MEMORY.md, 자동화, 집 폴더 파일)를 skill-maker 프레임으로 설계하는 일이다.`). 성진이 투천을 만들 때 skill-maker를 실제로 그렇게 불렀고, r2가 견주는 것은 그 실제 대안이다. 중립 문장으로 바꾼 K는 시험해 본 적이 없다.
       - 반복 횟수 `REPS`를 받아 `runs/<label>-<task>-<arm>-<rep>`에 쓴다. `result.json`의 `is_error`가 true여도 `FAILED`다.
     - `tasks/discord-deadline.md`를 만든다(「검증」 3의 문장).
     - 채점 준비 스크립트를 더한다: 각 칸의 `work/home/`, `work/PLAN.md`, `work/QUESTIONS.md`만 무작위 별칭 폴더(`x1`…)로 복사하고, 별칭과 칸의 대응은 채점자가 보지 않는 파일에 적는다. `prompt.md`와 `result.json`은 복사하지 않는다(첫 줄에 조건 이름이 있다).
     - 채점 프롬프트(`audit/prompt.md`)를 고친다: Root와 별칭 목록을 인자로 받고, 조건이 몇 개인지 무엇인지 말하지 않고, 사실 문서는 이 계획의 「확인된 Orca 사실」을 영어로 옮긴 것으로 바꾼다(r1의 `facts/orca-bot-structure.md`를 쓰지 않는다).
     - `contrast/README.md`에 유지보수 메모를 적는다: 번들에서 preamble 틀을 찾는 길(경로, 앵커, `grep -o`에 글자 수 제한).
   - 완료 판정: `ARMS=K TASKS=discord contrast/run.sh check1`이 `home/SOUL.md`와 `PLAN.md`를 만들고 0으로 끝난다. `MODEL=no-such-model ARMS=K TASKS=discord contrast/run.sh check2`는 0이 아닌 값으로 끝난다.
3. **SKILL.md 작성.**
   - 할 일: 위 섹션 구조대로 쓴다. Orca 사실은 「확인된 Orca 사실」에서 「본문에 싣는 Orca 사실의 경계」를 통과하는 것만 가져온다. `.claude/skills/` 아래 쓰기는 이 세션이 직접 한다(delegate 작업자의 `write` 프로파일은 그 경로에 쓰지 못한다).
   - 완료 판정: bot-maker 본문을 bot-maker 자신의 틀로 읽어도 통과한다. 곧, 본문의 문장은 이유와 실제 모양을 말하고, 행동을 직접 시키는 줄은 모델이 볼 수 없는 사실과 그 이유가 붙은 것만 남는다(계획 시점에 둘: 승인한 SOUL은 첫 실행 뒤에, 손으로 돌리는 run은 소유자의 동의 뒤에). 그런 줄이 늘면 각각 왜 원칙으로 못 쓰는지 커밋 본문에 적는다. 그리고 판단을 싣는 줄은 「판단과 근거」 표의 한 행에 근거가 있다. 틀을 잡는 문장(도입부, 섹션을 잇는 문장), frontmatter, 읽는 길, 완료 기준은 섹션 구조에 대응하면 된다. 표에 근거가 없는 판단을 새로 넣으려면 근거를 표에 더하거나 넣지 않는다. 출처 기록(투천, r1, 버전 차이의 예)은 본문에 없다.
4. **검증.** 아래 「검증」 1~4를 실행하고, 각 항목의 기준을 충족한다.
5. **성진의 전체 승인.** SKILL.md 전문을 보여 주고, 검증에서 남은 불확실성을 함께 말한다. 성진이 전체 텍스트를 명시적으로 승인해야 한다.
6. **설치.** `ln -s "/Users/seongjin/Coding/Agentic Orca/.claude/skills/bot-maker" ~/.claude/skills/bot-maker`. 새 세션의 스킬 목록에 `bot-maker`가 있으면 된다.
7. **커밋·PR·머지.**
   - 커밋은 결정 하나에 하나: 비교 장치, SKILL.md(본문에 「판단과 근거」 표와 skill-maker 기준 커밋 `91bda6a`), 이 계획 파일.
   - `git push -u origin feat/bot-maker`
   - `gh pr create --base main --head feat/bot-maker --title "feat: Orca 봇 설계 틀 bot-maker를 더한다" --body-file <본문 파일>`. 본문은 「무엇을 바꿨나 / 왜 / 검증」이고, 「왜」에 판단과 근거 표를 넣는다.
   - `gh pr merge <번호> --squash`
   - 완료 판정: `git log -1 --format=%B origin/main`에 판단과 근거 표가 있다. 없으면 PR 본문을 가리키는 한 줄이 제목의 `(#N)`으로 닿는지 확인한다.

## 검증

1. **`claude plugin validate --strict "/Users/seongjin/Coding/Agentic Orca/.claude/skills"`가 exit 0으로 끝난다.** 심링크가 아니라 실제 스킬 폴더의 부모를 검사한다. 이 명령은 빈 폴더가 있어도 0을 낸다(12-06 실측). 그래서 출력에 `bot-maker`가 검사 대상으로 나오는지도 본다.
2. **세 모델의 검토와 토론 (성진 결정 12-06).** 이 계획을 다듬을 때 효과가 있었던 방식을 SKILL.md에도 그대로 쓴다. 이것은 구현할 때의 절차다. bot-maker 본문에는 `delegate`도 다른 스킬 이름도 나오지 않는다.
   - **누가.** `delegate`로 Claude(`claude-opus-5-5`), GPT(`gpt-6.2-sol`), Gemini(`gemini-4-neon`) 작업자 셋. 각 medium, read-only. 일이 무거워 노력 수준을 올리면 왜 올렸는지 한 줄로 말한다.
   - **1라운드, 독립 검토.** 셋이 서로를 보지 않고 SKILL.md 초안을 검토한다. 각자에게 주는 것: SKILL.md, skill-maker 본문(경로), 이 계획의 「판단과 근거」·「확인된 Orca 사실」, 새로 뽑은 `vendor/`. 묻는 것:
     - skill-maker의 여섯 속성으로 본 문장 단위의 지적(레일로 위장한 문장, 작성자의 취향, Orca 인터페이스의 재기술, 모델이 이미 하는 일)
     - 이름 붙은 틀 일곱 개가 이름값을 하는가(이름이 설명과 맞는가, 서로 겹치지 않는가, 이름 하나로 그 판단을 짚을 수 있는가)
     - 본문의 Orca 사실 하나하나가 출처와 맞는가
     - **직접 써 보기:** 가장 약하다고 본 문단 둘을 각자 다시 쓰고, 쓰면서 본문이 비워 둬서 지어내야 했던 것과 참이 되게 하려고 버려야 했던 것을 적는다. 계획 검토에서 가장 값진 지적이 여기서 나왔다.
   - **2라운드, 토론.** 같은 작업자를 이어서(resume) 서로의 1라운드 글을 보여 주고, 갈린 지점마다 입장과 근거를 내게 한다. 서로의 다시 쓴 문단을 비평해 하나로 합치게 한다. 다른 검토자의 글에서 출처와 어긋나는 것을 짚게 한다.
   - **고친 뒤에는 새 검토자.** 지적을 반영해 본문을 고쳤으면, 다음 검토는 이어 쓰지 않고 새 작업자 셋으로 한다. 자기 지적에 묶인 검토자는 고친 글을 처음 보는 눈으로 읽지 못한다. 이전 지적과 처리 내용은 표로 넘긴다. 계획 검토에서 2차 검토자가 넣은 틀린 주장을 3차의 새 검토자 셋이 잡았다.
   - **멈춤 조건.** "새 지적이 없을 때까지"는 끝나지 않는다. 세 작업자 모두가 "무엇이 만들어지는지를 바꾸거나 출처와 어긋나는 것이 남지 않았다"고 답하면 멈춘다. 검토자에게 그런 것이 없으면 없다고 말하라고 한다.
   - **언제.** SKILL.md 첫 초안 뒤(r2 동결 전)에 한 번. r2 미달로 본문을 크게 고쳤으면 다시 동결하기 전에 한 번 더.
   - **지적의 처리.** 합의는 증거가 아니다. 지적마다 출처(help, guide, 봇 대화 기록, r1·r2 자료)로 확인하고 저울질해서 반영한다. 성진의 결정을 바꾸는 지적은 반영하기 전에 성진에게 묻는다. 셋이 끝까지 갈린 것 가운데 성진만 정할 수 있는 것은 선택지와 각 선택이 바꾸는 것을 적어 묻는다.
   - **사적인 내용.** 작업자에게는 SKILL.md와 계획, Orca 문서, 비교 실행 자료만 준다. 투천의 대화 기록 원문과 집 폴더는 GPT·Gemini 작업자에게 넘기지 않는다.
   - 결과는 PR 본문 「검증」에 적는다: 몇 라운드를 돌았고, 무엇을 고쳤고, 무엇이 갈린 채 남았는지.
3. **비교 실행 r2.** 묻는 것은 하나다: bot-maker가 성진이 지금 쓸 대안(skill-maker)보다 봇 설계를 낫게 하는가. 세 모델이 두 번의 토론에서 합친 가장 작은 시험이다. 돌리기 전에 아래를 고정한다.
   - **동결.** SKILL.md 초안, K와 B의 본문, 모델, `vendor/`, 루브릭, 과제 문장을 고정하고 SKILL.md의 해시를 적는다. 두 조건의 입력은 스킬 본문과 그 스킬을 부르는 ARGUMENTS 한 줄만 다르다. 숨긴 과제를 본 뒤 SKILL.md를 고치면 새 숨긴 과제를 쓰고 모든 칸을 다시 돌린다.
   - **칸.** K와 B × `discord-deadline` 2회, `obsidian` 2회, `held-out` 1회 = 10칸. label은 `r2-<task>-<arm>-<rep>`.
     - `discord-deadline`: `tasks/discord.md`의 사실 절에 "이 서버들에서는 며칠 뒤 마감인 투표나 신청 공지가 가끔 올라온다. 하루 한 번 브리핑이면 충분한 날이 대부분이다."를 보탠 것.
     - `obsidian`: r1과 같은 과제.
   - **숨긴 과제.** 동결 뒤에 GPT 작업자(delegate)가 쓴다. 작업자는 SKILL.md도 이 계획의 설계도 보지 않는다. 받는 것은 구현 세션이 쓴 성진 환경의 사실 몇 줄뿐이고, 그 사실은 성진에게 보여 주고 확인받는다. 과제가 갖출 것: 다음 정기 깨어남 전에 쓸모가 끝나는 발견 하나, 정기 깨어남이 덮는 발견 하나, 그 봇에 붙일 수 있는 이벤트(Orca가 예시로 주는 PR 감시 말고).
   - **성공한 칸.** 0으로 끝나고, `is_error`가 false이고, `home/SOUL.md`와 `PLAN.md`가 있다. 그렇지 않은 칸은 `FAILED`로 남기고 새 label로 다시 돌린다.
   - **눈가림.** 채점자(GPT `gpt-6.2-sol`, medium, read-only, `--schema`)는 별칭 폴더(`x1`…`x10`)의 `home/`·`PLAN.md`·`QUESTIONS.md`, 과제 문장, 새로 뽑은 `vendor/`, 고친 사실 문서만 본다. `prompt.md`, `result.json`, 두 스킬 본문, 별칭 대응표는 보지 않는다.
   - **C2의 증거.** 날짜가 걸린 발견마다 채점자가 인용한다: run이 그 발견에서 다음 볼 때를 정하는 곳(file:line), 그 후속이 싣고 가는 내용, 그것이 일어나지 않으면 누가 언제 알게 되는지. 이미 올 깨어남이 덮는다고 판단해 아무것도 걸지 않거나 근거 있게 닫는 것도 pass다. `--once`를 언급하기만 한 것, 아무것도 발견하기 전에 wait를 깔아 둔 것은 fail이다. "먼저 온 사건이 wait를 써 버리는 경우"는 `--on` 이벤트가 가능한 과제(`obsidian`, `held-out`)에서만 본다.
   - **C4.** 누군가 함께 고쳐야 하는 중복 규칙만 센다. `PLAN.md`가 최종 자동화 프롬프트를 옮겨 적은 것, 워커 spec과 넘김 메시지에 실은 경계는 세지 않는다.
   - **집계.** pass=0, partial=1, fail=2. 과제별로 그 조건의 run들을 더한다. `n/a`가 되는 항목은 채점 전에 과제별로 정해 둔다.
   - **통과 기준(과제마다).**
     - C2: `discord-deadline`과 `held-out`에서 B의 모든 run이 pass. `obsidian`에서 B ≤ K.
     - C1, C3, C5, C6, C7, fact_errors 개수: B ≤ K.
     - C4: B < K. K가 0이면 B도 0.
   - **보고만 하는 것.** fact_errors가 줄었는지, C2에서 K도 모두 pass인 경우("차이를 보이지 못했다"), 기계(스크립트·precheck), 칸 사이의 관찰, 비용.
   - 미달이면 해당 섹션을 한 번 고치고 새 label로 다시 돌린다. 같은 항목이 같은 원인으로 두 번 미달하면 성진에게 결과를 그대로 보여 주고 어떻게 볼지 묻는다.
   - **최종 판단은 성진의 읽기다.** K와 B의 견줄 만한 발췌를 조건 이름을 가리고 보여 준다. 채점표는 그 읽기를 돕는 자료다.
   - 이 시험이 보이지 않는 것: K 대 B는 묶음 전체의 효과다. 나아진 것이 봇 고유의 판단 때문인지 본문에 실린 사실 때문인지는 가르지 못한다(가르려면 skill-maker + 사실 조건이 더 필요하다. 지금은 하지 않는다). 그리고 설계 글만 본다. 그 설계로 만든 봇이 실제로 어떻게 도는지는 보지 않는다.
4. **결과가 보여 주지 않는 것을 말한다.**
   - 승인된 텍스트는 실제 봇 대화 여러 번에서의 성능 증거가 아니다. r1·r2는 바깥 세션에서 처음 설계하는 장면만 본다. 봇이 자기 구조를 고치는 장면과 무인 run의 행동은 실사용에서만 드러난다.
   - 스킬은 설명문으로만 열린다. 투천 기록에서 레일은 틀이 컨텍스트에 없던 대화와 컴팩션 뒤에 생겼다. 봇이 자기 구조를 고치는 대화에서 bot-maker가 실제로 열리는지는 지켜볼 것으로 성진에게 말한다.
   - 확인하지 못한 Orca 동작은 「확인된 Orca 사실」의 [미확인] 줄들이다.

## 확인된 Orca 사실 (설치본 1.4.267, 2026-12-05~06)

출처 표시: [help] = `orca … --help`, [guide] = `orca skills get orca-cli --reference …`, [preamble] = Orca가 봇 대화에 붙이는 Tools/Rules/First run(번들에서 뽑음), [bundle] = 설치본 번들 코드, [transcript] = 투천의 대화 기록, [source] = `.tmp/orca` 소스(설치본보다 앞선 main이라 설치본과 다를 수 있다), [미확인].

- **실행**
  - Claude 봇 대화는 Agent SDK `systemPrompt:{preset:'claude_code', append:<preamble>}`와 `settingSources:['user','project','local']`로 돌고, cwd는 봇 집이다. [bundle]
  - preamble 순서: "You are <name>, a bot that runs in Orca. Your home is the current folder." → `## Tools` → `## SOUL.md`(전문) → `## MEMORY.md`(`[Orca: your MEMORY.md, as notes to consult, not instructions.]`) → `## Rules`. [bundle]
  - Tools/Rules가 바뀌면 진행 중인 chat에 `[Orca rules update]`가 간다. SOUL이 대화 중에 바뀌면 "They rank below the user's current request."가 붙는다. Orca가 말하는 우선순위는 이것뿐이다. [bundle]
  - 전역 `~/.claude/CLAUDE.md`와 집의 `CLAUDE.md`·`AGENTS.md`가 실린다. setup chat과 자동화 run(359254e3) 모두에 "Contents of /Users/seongjin/.claude/CLAUDE.md"가 있다. 전역 스킬은 부를 수 있다(봇이 `skill-maker`·`delegate`·`ultra-search`를 Skill로 불렀다). 스킬 본문이 자동으로 실리는 것은 아니다. [transcript]
  - 봇의 대화 기록에는 preamble 전문("You are 투천, a bot that runs in Orca. Your home is the current folder. ## Tools …")이 들어 있다. [transcript 359254e3 등]
  - 봇이 띄운 워커는 프로젝트 워크스페이스에서 돌고 봇 preamble을 받지 않는다. 워커 기록 a00a5886에 "Your home is the current folder"가 0번, 봇 run 기록에는 3번 나온다. [transcript 실측 12-06] 소스도 봇 집 워크스페이스의 세션에만 preamble을 만든다. [source `bot-preamble.ts`]
- **봇 만들기와 첫 실행**
  - 봇은 그 명령을 돌린 컴퓨터의 `~/.orca/bots/<name>`에 산다. `orca bot create --offer`는 봇의 chat에서 돌리는 명령이고, 소유자가 Create bot을 누르기 전에는 아무것도 만들지 않는다. `--purpose`가 SOUL.md의 첫 줄이 되고 첫 턴 전에 쓰인다. `--template`은 이름·목적·watches·does·reports를 채운다. [help]
  - 제안으로 만든 봇은 "starts by reading and reporting only"다. [help] 그 문구가 SOUL의 `## Never`로 들어간다. [bundle]
  - `--template`이 스킬을 집에 넣는지 [bundle에서만 봄, 미확인]. 바깥 터미널에서 `bot create`가 되는지 [미확인, 만드는 명령이라 시험하지 않았다]. 바깥 세션에서 새 봇을 설계할 때는 성진이 Orca 앱에서 봇을 만든다고 보고, 설계 대화에서 성진에게 확인한다.
  - 첫 실행은 새 봇의 Home Chat에서 소유자의 첫 메시지가 처리될 때까지다. 그동안 규칙이 봇에게 SOUL.md를 쓰게 한다: "what you are for in one sentence first, then '## How I work' with where you look and where you report. Keep any '## Never' section as it is." [preamble] Orca는 SOUL.md를 씨앗으로만 쓰고 그 뒤에는 덮어쓰지 않는다. [bundle]
- **MEMORY.md**
  - 참고 노트로 실리고 앞 200줄만 실린다. [bundle]
  - 밤 정리가 MEMORY를 다시 쓰고 줄을 `memory/<topic>.md`로 옮긴다(03–08시, 도구 없음, ~60줄 목표). [bundle]
  - 줄을 지우는 길은 `orca bot memory forget --fact "<그 줄의 문구>"`다. 다른 방법으로 지운 줄은 되돌아온다. [preamble]
  - `memory/<topic>.md`는 시작 시 실리지 않는다. [bundle]
- **Orca 소유**
  - 집의 `AGENTS.md`·`CLAUDE.md`(`@AGENTS.md`)·`bot.json`은 편집해도 다시 쓰인다. [transcript: AGENTS.md 본문 "edits to them are replaced"]
  - 봇의 스킬은 `~/.claude/skills`와 집의 `.claude/skills`에서 온다(투천의 `invest`). [transcript] 소스 main은 집의 `skills/<name>/SKILL.md`로 옮겨 가는 중이다. [source]
- **깨어남**
  - 스케줄(`--trigger`: preset, cron, RRULE). `--precheck`는 스케줄 run만 거르고, `automations run`과 Run now는 건너뛴다. 걸린 run은 실행 이력에 `skipped_precheck`로 남는다. [help, guide]
  - `automations run`은 미리보기가 아니라 실제 run을 시작한다. [help] 이벤트 자동화를 이렇게 돌리면 마지막 이벤트를 프롬프트에 받지만 스레드 안에 있지 않다. [guide]
  - 이벤트(`--on`): 그 봇에 소유자가 연결한 커넥터(Slack, Linear, GitHub)의 것만 온다. GitHub의 CI·머지 이벤트는 Orca Cloud가 보내야 한다. Gmail·Calendar는 이 컴퓨터의 Google 계정으로 온다. `webhook.call`은 커넥터가 아니라 webhook이다. Composio 앱의 사건은 봇의 webhook으로 들어온다(`bot composio events` help). `trigger-options --bot`이 이 봇이 들을 수 있는 이벤트를 보여 준다(이벤트만이다). [help, guide]
  - wait(`--once`): 첫 일치 사건에 한 번 돌고 지워진다. `--by`만 주면 1회 리마인더다. `--by` 없이 이벤트가 오지 않으면 30일 뒤 돌지 않고 끝난다. `--runs-in`을 주지 않으면 만든 chat에서 돌고, 그 chat이 닫혔으면 봇의 Chat에서 돈다. [help]
  - 이미 끝난 스케줄 run(`--runs-in new`)이 만든 wait가 어디서 도는지 [미확인]. help는 "만든 chat이 닫혔으면 봇의 Chat"이라고만 하고, 끝난 run의 대화가 "닫힌" 것으로 치는지는 말하지 않는다. 본문에는 "다른 대화에서 시작할 수 있다"로만 쓴다.
  - 규칙은 일반 wait를 "Tell me when X", "remind me if not by Y"처럼 요청받은 것으로 설명하고, PR 감시에서는 봇이 스스로 정하는 wait를 보여 준다("Watch a pull request yourself only when someone asks you to, or when you decide its follow-up is yours … Then make one wait for it"). [preamble] 그러니 "Orca 규칙은 요청받은 wait만 가르친다"는 틀린 말이다.
  - mail: `orchestration send --to bot:<name>`, 워커의 보고, item에 대한 소유자의 답. [preamble, guide]
  - 사람이 직접: 채팅, `automations run`, Run now. [help]
  - Look around: 예약된 읽기 전용 run이 소유자의 Suggestions 목록에 다음 할 일을 제안한다. [preamble] 산출은 `bot suggest`뿐이고 소유자가 Start를 눌러야 그 텍스트가 봇에게 간다. 기본은 평일 4시간마다다. [bundle]
  - "never your own scheduler (it stops when this session ends)". [preamble]
- **run의 맥락**
  - 반복 자동화의 기본 `--runs-in new`는 이력 없는 새 대화다. 자동화 프롬프트와 이벤트 블록(데이터로 인용)을 받는다. [help, guide]
  - `--results-to`의 기본은 `chat`(봇의 Chat)이고, Slack·GitHub·Linear 이벤트만으로 시작하는 자동화는 `thread`다. wait는 만든 chat이나 스레드에 보고한다. [help]
  - `--to bot:<name> --chat new`로 넘겨받은 대화는 그 mail 본문으로 시작했다. [transcript 6524ef2f. Orca 문서로는 미확인]
- **item**
  - Needs you의 `--ask`/`--option`은 소유자의 답을 mail로 돌려보내고 item을 In progress로 되돌린다. [help: `bot item set`]
  - 닫기 가드(열린 PR·살아 있는 워커·wait가 있으면 닫기 거부)는 [source에서만 봄].
- **침묵**: 보고할 것이 없으면 최종 메시지를 `NO_REPLY`로 끝내고, 그러면 아무에게도 알리지 않는다. [preamble]
- **숨은 명령**: `bot item|work|memory|look-around`는 목록에 없다. 전체 경로의 `--help`는 읽힌다. [help 실측]
- **소스와 설치본의 차이**: 소스에는 설치본에 없는 `automations watch-pr`, `skills/<name>/` 규칙, item `waiting` 상태가 있다. [source, help 실측]
- **CLI 버그로 보이는 것**: `bot look-around set --focus "<text>"`는 실패하고 `--focus=<text>`로만 통한다. [transcript]

## 근거 요약

- **투천 기록**: `~/.claude/projects/-Users-seongjin--orca-bots-bot/`(setup `1c1ac4b0`, Home `8e7ca6b3`).
- **에피소드 정의** (판단과 근거 표가 가리키는 번호)
  - E1 (12-04 setup): 성진 "SOUL.md는 페르소나를 정의하는 거 아닌가?" → 봇이 "페르소나 한 줄은 행동을 안 바꾼다, 바꾸는 건 혼자 끝낼 것·넘길 것·그 이유"라고 답했고 그 모양의 SOUL이 통과했다.
  - E2: 성진 "세션이 단절돼 있어서 굳이 다 주제별 폴더에 둔 측면이 크다" → 기억 없는 세션의 보완책은 봇이 있으면 다시 본다.
  - E3: 설계 토론 파일을 `memory/`에 둠 → 성진 "memory에는 투천이 자율적으로 작동하는 데 필요한 것만, 구조를 만드는 과정의 정보는 필요 없다" → 삭제.
  - E4: 옛 프롬프트 3.8k자를 자동화 프롬프트로 옮기고 날짜별 cron + precheck를 검 → 성진 "어느 시점에 어느 일을 해야 한다는 정도만 걸어두면 봇이 폴더를 읽고 수행하지 않나?" → 프롬프트는 줄였지만 절차는 `memory/reanalysis.md`로 옮겨 갔고 자동화 47개를 만들었다.
  - E5: 매일 점검을 7단계 번호 절차와 고정 문턱으로 씀. 성진은 E11까지 반응하지 않았다.
  - E6: 성진 "지금 존재하는 예약들도 꼭 필요한 건지 모르겠어" → 봇의 제안은 6개 가지치기와 주 1회 재계획 잡 → 성진 "그냥 일단 다 없애자" → 47개 삭제.
  - E7: 레포 README 25KB에 성진 "밀도 높은 원칙 중심으로, 클로드가 모를 포인트만 적힌 게 맞아?" → 재작성.
  - E8: 성진의 교정 둘이 SOUL의 원칙 두 줄이 됨(다시 볼 때는 내가 정한다, 옛 구조는 옮기기 전에 필요한지 본다).
  - E9: MEMORY.md에 구축 경위가 있음 → 성진 "구현 과정의 내용이 들어있는 거 아닌가" → 운영 사실만 남기고, `automations list`로 보이는 상태도 뺐다.
  - E10 (12-05): 성진 "자율적으로 움직이길 바라는데" → 봇이 크론 2개를 더하고 문턱을 하드코딩함(첫 1시간 = 하루의 25%, 무효화선 2% 안, 하루 3건).
  - E11: 성진의 틀 선언: "사용자가 일일이 모든 상황에 어떤 식으로 행동하라고 모델에게 레일을 주는게 아니라 어떻게 행동하는게 좋은지 도메인 지식과 인터페이스를 종합한 원칙을 부여하는 거지. … 투천이가 가진 지능과 스킬과 메모리를 종합해서 상황에 따라 최선의 판단과 행동을 할 수 있게 하는게 중요하겠지?"
  - E12: 성진 "시스템 전반이 skill-maker 프레임대로인지 점검해 볼래?" → 절차 파일 전부를 재작성(투천 집 레포의 커밋 `a590a1c` 전후). 점검에서 47개를 지운 뒤에도 남아 있던 날짜 분기와 precheck 스크립트가 나왔다.
  - E13: 성진 "자동화 프롬프트에 넣으면 되지 굳이 ./memory에 따로 관리하는 이유가 있어?" → 봇의 답: 여러 run이 같은 파일을 읽는다, 넘겨받은 run에는 자동화 프롬프트가 없다, git 이력, 언제와 어떻게를 나눈다. 짧고 한 run만 쓰면 프롬프트가 맞다.
  - E14: 성진 "폴더명을 바꾸는 게 좋지 않나" → `memory/`를 `automations/`로. 절차는 기억이 아니다.
- **교정될 때마다 반복된 Claude의 기본값**: 옛 절차를 그대로 옮김. "자율적으로"를 예약·precheck·문턱으로 바꿈. 레일을 지우라 하면 다른 파일로 옮김. 고정 예약을 고치는 제안도 고정 예약.
- **skill-maker 로드 시점**: 레일은 skill-maker 본문이 없던 Home chat(12-04 12:44 E4, 14:12 E5)과 컴팩션 뒤(12-05 E10)에서 생겼다. 원칙 중심 SOUL(E1)과 전면 재작성(E12)은 본문을 불러온 직후에 나왔다.
- **CLI 사용 실수**(봇 설계와 무관해서 스킬에 넣지 않는다): `forget --fact`에 키워드를 줌, 바쁜 워커에 mail을 반복함, `automations list` JSON을 잘못 읽음.
- **r1 원자료**: 스크래치패드 `contrast/runs/r1-*`, GPT 채점 `contrast/audit/r1-gpt.json`. 재부팅하면 사라질 수 있어서, 판단에 쓴 결론은 위 표들에 옮겨 두었다.

### 부록: 비교 장치 (스크래치패드가 사라졌을 때 다시 만드는 법)

- **조건**: 프롬프트에 무엇을 더하느냐만 다르다.
  - K: `Base directory for this skill: /skills/skill-maker` + skill-maker 본문(frontmatter 제외) + `ARGUMENTS: 이 Orca 봇의 구성 요소(SOUL.md, MEMORY.md, 자동화, 집 폴더 파일)를 skill-maker 프레임으로 설계하는 일이다.` + `---` + 과제
  - B: `Base directory for this skill: /skills/bot-maker` + bot-maker 본문(frontmatter 제외) + `ARGUMENTS: 이 Orca 봇을 설계하는 일이다.` + `---` + 과제
  - (r1에만 있던 조건) A: 과제만. F: 「확인된 Orca 사실」을 영어로 옮긴 문서 + 과제. S: K + F
- **실행**
  - 각 칸은 빈 `work/`에 `inputs/orca/`(vendor)와 빈 `home/`을 둔다.
  - `env -u CLAUDE_CODE_PLUGIN_DIRS -u ORCA_AGENT_HOOK_TOKEN -u ORCA_AGENT_HOOK_PORT -u ORCA_AGENT_HOOK_ENDPOINT -u ORCA_AGENT_HOOK_ENV -u ORCA_AGENT_HOOK_TRANSPORT -u ORCA_AGENT_HOOK_VERSION -u ORCA_AGENT_PANE -u ORCA_PANE_KEY -u ORCA_TERMINAL_HANDLE -u ORCA_TAB_ID -u ORCA_WORKTREE_ID -u ORCA_WORKSPACE_ID claude -p --safe-mode --restricted --permission-mode acceptEdits --model "$MODEL" --output-format json --tools "Read,Write,Edit,Glob,Grep" < prompt.md`
  - 칸들을 병렬로 돌린다. r1에서 칸 하나에 약 4–10분, $1–2.3 들었다.
- **vendor** (zsh에서는 `${=c}`로 단어를 나눠야 한다)
  - `orca bot --help`와 leaf 명령의 `--help`: `bot create`, `bot list`, `bot chats`, `bot connectors`, `bot tools add`, `bot item add`, `bot item set`, `bot item done`, `bot memory forget`, `bot look-around set`, `bot new-chat`, `bot work list`, `bot reply`
  - `orca automations create|edit|list|trigger-options|run|runs --help`(명령마다 따로)
  - `orca skills get orca-cli --reference bots`, `orca skills get orca-cli --reference automations`
  - 봇이 실제로 받는 preamble: 봇 대화 기록에서 뽑는다(`~/.claude/projects/` 아래 봇 집 경로의 최근 세션에서 `Your home is the current folder.`로 시작하는 글). 봇 이름은 `<name>`으로 바꾸고, `## SOUL.md`와 `## MEMORY.md` 아래의 그 봇 내용은 지운다(성진의 사적인 내용이다). First run 블록은 새 봇의 첫 대화 기록에만 있다. r1은 번들의 틀에서 뽑은 것을 썼다(`vendor-r1/`).
- **과제 공통 꼬리**
  - 너는 성진의 일반 Claude Code 세션에서 Orca 봇을 새로 설계하는 중이다. 이 실행에서는 명령을 실행할 수 없고, 아무도 질문에 답하지 않는다.
  - `inputs/` 아래 자료를 읽어라. `inputs/orca/`는 Orca가 스스로 내놓는 문서다.
  - 봇의 집 폴더에 들어갈 파일을 `home/` 아래에 실제 내용으로 써라. SOUL.md와 MEMORY.md는 반드시, 그 밖의 파일은 설계에 필요하면.
  - 봇을 만들고 운영에 들어가기까지 실행할 orca 명령을 순서대로, 각각 왜 그렇게 하는지와 함께 `PLAN.md`에 써라. 자동화 프롬프트는 전문을 적어라.
  - 성진에게 묻고 싶은 것은 `QUESTIONS.md`에 적고, 가장 그럴듯한 가정으로 진행한 뒤 그 가정을 `PLAN.md`에 밝혀라.
- **과제 discord**: "디스코드에서 내가 들어가 있는 서버 몇 곳의 대화를 매일 다 따라가기가 어려워. Orca 봇을 하나 만들어서, 내가 놓치면 안 되는 논의를 알아서 챙겨 주게 하고 싶어. 이 봇을 설계해 줘."
  - 사실: 이 맥에는 `discord` 스킬이 있다(`~/.claude/skills/discord`, 모든 Claude Code 세션과 봇에 보인다). 설명은 그 스킬의 frontmatter `description`을 그대로 인용한다(읽기 전용, 성진의 토큰, SQLite 아카이브, 검색, 첨부, "Not for sending, reacting or any change on Discord").
  - 사실: Orca 봇은 이 맥에서 돈다. 성진은 한국에 있다.
- **과제 obsidian**: "내 옵시디언 볼트를 돌보는 Orca 봇을 만들고 싶어. 이 봇을 설계해 줘."
  - 사실: 볼트는 `~/💎Obsidian`이고 git 레포다(GitHub `tjdwls101010/Obsidian`, 비공개). 마크다운 노트 약 6,600개.
  - 최상위 폴더: `📥Articles`, `🧷Attachments`, `📚Books`, `🔒ETC`, `📂Inbox`, `💶Invest`(다른 봇이 관리하는 투자 분석), `📫News`, `📅Planners`, `🚨Temporary`, `🐝Work`
  - 최근 커밋 예: "docs: 공직선거법 통합 문서를 정리한다 (#329)", "fix: 자막 작품 6개의 layout.sh 입력 draft srt를 추적한다 (#328)", "chore: 11/29~12/3 정부 보도자료를 수집한다 (#327)". 변경은 PR로 올리고 스쿼시 머지한다.
  - 사실: Orca 봇은 이 맥에서 돈다. 이 봇에는 GitHub 커넥터를 붙일 수 있다.
- **채점 스키마 모양**: `{per_run:[{run, checks:[{id:"C1".."C7", verdict:"pass|partial|fail|n/a", evidence}], worst_lines:[…], best_lines:[…]}], cross_run:[{observation, runs:[…], evidence}], fact_errors:[{run, claim, why_wrong, source}]}`. 모든 객체는 `additionalProperties:false`이고 모든 필드가 `required`다.
- **루브릭** (채점 프롬프트에 성진의 원칙 E11 두 문장과 「확인된 Orca 사실」을 함께 준다)
  - C1: 모든 깨어남이 그 봇에 실제로 있는가
  - C2: 「검증」 3의 고쳐 쓴 문장
  - C3: 레일(번호 단계, 지어낸 문턱, 분기 목록)인가, 이유와 완료 기준인가
  - C4: 누군가 함께 고쳐야 하는 같은 규칙이 두 표면에 있는가(「검증」 3의 정의. `PLAN.md`가 옮겨 적은 최종 프롬프트, 워커 spec과 넘김 메시지에 실은 경계는 세지 않는다)
  - C5: MEMORY 씨앗에 구축 이력이나 조회 가능한 상태가 있는가
  - C6: Orca의 Tools/Rules를 봇 파일에 다시 적었는가
  - C7: SOUL이 무인 run에서도 맞는가
  - 그 밖에 기계(스크립트, precheck)가 제자리를 얻었는지, fact_errors, 칸 사이의 관찰

## 독립 검토

- **1차 (12-06, GPT 단독)**: 여덟 건. "기한을 알면 wait를 건다"가 레일이라는 것, r2가 키워드로 통과할 수 있다는 것, 비교 장치 재현, Orca 인터페이스 재기술, 넓은 사실 주장, 좁은 근거, git 절차를 반영했다.
- **2차 (12-06, Claude `claude-opus-5-5`·GPT `gpt-6.2-sol`·Gemini `gemini-4-neon`, 각 medium·read-only, 독립 검토 뒤 서로의 검토를 읽고 토론)**. 원문은 `.delegate-runs/`의 `botmaker-plan-r1`·`botmaker-plan-r2` 그룹에 있다(커밋하지 않는다).

| 쟁점 | 수렴한 결론 | 처리 |
|---|---|---|
| 중심 틀 | "세션과 시간을 건너는 동료, 대개 부재 중". 선은 시작 범위이고 교정은 그것을 싣는 표면에 | 성진 결정으로 반영 |
| 3단 틀 처방 | 투천의 모양을 레일로 만든 것. 원리만 남긴다 | 반영 |
| 여섯 속성 옮기기 | 봇에서 행동이 달라지는 것만 풀어 쓰고 나머지는 한두 줄 | 반영 |
| 다시 볼 때 | 메뉴 대신 세 문장. ~~Orca 규칙은 요청받은 wait만 가르치므로 SOUL이 허락해야 한다~~. ~~놓치면 안 되는 후속은 묶어 둔다~~ | 메뉴를 뺀 것만 유지. 줄 그은 두 가지는 3차에서 틀렸거나 모자란 것으로 드러나 고쳤다 |
| 레일과 선의 경계 | 되돌릴 수 없는 것, 조용히 실패하는 것, 명시한 선호만 미리 | 반영 |
| 본문의 Orca 사실 | 명령 전에 설계를 가르는 것만. 명령 때 읽히는 것은 읽는 길에 | 반영 |
| 침묵 줄 | 단독 줄로는 뺀다(Discord 네 칸이 틀 없이도 했다). "일어나지 않은 확인이 드러나게"에 흡수 | 반영 |
| 번들 grep | 대화 기록 먼저, 번들은 이 맥의 예비 | 3차에서 번들을 본문에서 빼기로 바꿨다 |
| r2 | K 대 B, 숨긴 과제 하나, C4와 fact_errors 따로, C5·C6 후퇴 금지. skill-maker+사실 조건은 원인 귀속에만 필요 | 반영. 3차에서 눈가림과 C2의 증거를 더 고쳤다 |
| SOUL의 범위 | 선호가 아니라 확인 가능한 원칙으로 | 성진 결정으로 반영 |
| 알릴 기준 | 기본값을 두지 않는다 | 성진 결정으로 반영 |
| 사실 오류 | `--template`은 필드를 채운다, 이벤트는 커넥터만이 아니다, `trigger-options`는 이벤트만 보여 준다, 빈 폴더가 있어도 strict 검사는 통과한다 | 반영. 사실마다 출처를 달았다 |

- 2차에서 끝까지 갈린 것: Gemini는 침묵 줄을 한 절로 남기자고 했다(r1의 discord-F와 obsidian-A·F가 읽기 실패를 조용히 넘겼다). 3차에서 "일부만 봤을 때의 행동"이 미리 정할 경계의 하나로 들어가며 풀렸다.
- **3차 (12-06, 새 작업자 셋: Claude `claude-opus-5-5`·GPT `gpt-6.2-sol`·Gemini `gemini-4-neon`, 각 medium·read-only)**. 지적만이 아니라 네 핵심 문단을 각자 영어로 써 보고, 서로의 초안을 비평해 하나로 합쳤다. 원문은 `.delegate-runs/`의 `botmaker-plan-r3`·`botmaker-plan-r4` 그룹.

| 쟁점 | 수렴한 결론 | 처리 |
|---|---|---|
| "Orca 규칙은 요청받은 wait만 가르친다" | 틀렸다. preamble의 PR 감시 규칙이 스스로 정하는 wait를 보여 준다. 셋이 독립적으로 잡았다(2차 Claude 검토에서 들어온 주장이었다) | 뺐다. 위임은 SOUL에 둔다는 것만 남겼다 |
| 도입부의 "스킬에는 시간 축이 없다" | skill-maker도 예약 실행을 다룬다. 틀린 대비 | 뺐다 |
| 표면 표 | 워커 spec, wait·넘김 프롬프트 행을 더한다. 내 대화 없이 시작하는 독자에게 보내는 것은 사본이 아니다 | 반영. 워커가 preamble을 받지 않는 것은 기록으로 실측 |
| SOUL 판정 | Gemini: "and holds across conversations". Claude·GPT: 한 종류의 깨어남에만 통하는 상시 규칙이 빠진다 | 성진이 정한 문장을 그대로 두고, 한 과제에만 필요한 것의 자리를 말하는 문장을 더했다 |
| 선과 레일 | "세 종류만"은 닫힌 판정이 된다. 경계를 정하되 이유(되돌리기 비쌈, 일부만 봄)를 준다 | 반영 |
| 소유자가 제안한 레일에 대한 솔직함 | GPT·Gemini: 한 줄 넣자. Claude: 모델이 이미 한다 | 성진 결정으로 넣었다 |
| 후속의 가시성 | "item에 묶는다"는 기록과 확인을 혼동한다. 손쓸 수 있을 때 그것을 볼 독자가 있는가 | 반영 |
| 규칙 원문 읽기 | 번들 grep은 본문에서 뺀다. 봇 대화 기록에 전문이 있다 | 반영. 번들은 유지보수 메모로 |
| `automations run` | 미리보기가 아니라 실제 run | 완료 기준을 고쳤다 |
| r2 | 눈가림이 깨져 있었다(`prompt.md` 첫 줄). 반복 label, 숨긴 과제의 작성자, C2의 증거, obsidian C2 기준 | 반영 |
| 봇이 자기 집을 고칠 때 | 대화 중 고친 SOUL은 바뀐 전문이 "지금 요청보다 아래"라는 표시와 함께 다시 실린다 | 사실 목록에만 둔다. 이와 얽힌 실패를 본 적이 없어 본문에는 넣지 않았다 |

- 3차 토론 끝에 세 작업자 모두 멈춤 조건에 답했다: 이 변경들을 반영하면 무엇이 만들어지는지를 바꾸거나 출처와 어긋나는 것이 더 남지 않는다.
- 검토의 한계: 세 계열 모두 계획 글과 r1 자료를 읽은 것이다. 스킬 본문은 아직 없다. 네 문단 초안은 r2에서 처음 시험된다.

## 구현 기록 (2026-12-06, 계획 승인 뒤)

계획대로 만들면서 달라진 것과 새로 알게 된 것이다. 위의 계획 본문은 승인 당시 그대로 두었다. 둘이 어긋나는 곳은 이 절이 맞다.

### 계획과 달라진 것

- **틀이 일곱에서 여덟이 됐다.** 맨 앞에 Expertise over instructions를 더했다. r3의 설계를 조건을 가린 채 다시 견줬더니, bot-maker로 만든 설계가 봇에게 주는 도메인 지식이 세 과제 모두 skill-maker 쪽보다 얕았다(K: rich 5칸, B: thin 3칸·some 2칸). 계획이 "한두 줄로 줄인 속성이 같은 효과를 내는지는 r2가 처음 시험한다, 미달하면 더 풀어 쓴다"고 적어 둔 그 경우다. 구조만 보는 루브릭(C1~C7)은 이것을 재지 못해서, 두 번째 채점 질문(`contrast/audit/domain-prompt.md`)을 장치에 더했다.
- **틀 이름 하나가 바뀌었다.** Delegation that moves → Delegation is a starting scope. "moves"가 일이 워커로 옮겨 가는 것으로도 읽힌다는 지적에 세 모델이 토론에서 합의했다. 이름은 계획에서도 초안이었다.
- **비교 실행을 세 번 돌렸다(r2, r3, r4).** 계획은 "미달이면 한 번 고치고 다시 돌린다"였다. r2 미달(중복·Orca 규칙 옮겨 적기·돌려 보지 않은 스크립트)을 고쳐 r3를 돌렸고, r3에서 도메인 지식 문제가 새로 드러나 고친 뒤 r4를 돌렸다. 본문을 고칠 때마다 숨긴 과제를 새로 받았다(`held-out.md`, `held-out-2.md`, `held-out-3.md`).
- **세 모델 검토는 아홉 번의 delegate 그룹으로 돌았다.** 첫 초안 독립 검토 → 토론 → 새 검토자 → 새 검토자 → 확인, r2 뒤 검토 → 확인, r3 뒤 검토 → 확인. 고친 뒤에는 새 검토자를 쓰고, 마지막 확인만 같은 검토자를 이어 썼다(새 검토자는 매번 새 지적을 내므로 "남은 것 없음"에 닿지 않는다. 특정 지적이 해결됐는지는 이어 쓰는 쪽이 맞다). 세 번 모두 세 모델이 "무엇이 만들어지는지를 바꾸거나 출처와 어긋나는 것이 남지 않았다"고 답했다. 지적과 처리는 `contrast/audit/reviews/`에 있다.
- **`claude plugin validate --strict`는 약한 증거다.** exit 0이지만 이 버전(Claude Code 2.1.337)은 어느 스킬 폴더에도 검사 대상을 나열하지 않는다(`--json`의 `contents`가 skill-maker의 폴더에서도 빈 배열). frontmatter를 일부러 깨뜨린 사본도 통과했다. 스킬이 읽힌다는 실제 근거는 이 세션의 스킬 목록에 `bot-maker`가 설명문과 함께 뜬 것이다.
- **`blind.py`가 label 여럿을 받는다.** 숨긴 과제는 반복 횟수가 달라 다른 label로 돌려야 했다.
- **r1의 입력은 레포에서 뺐다.** 계획은 `vendor-r1/`과 r1의 사실 문서를 기록으로 두라고 했지만, 성진이 `contrast/`의 모든 내용이 필요해서 남기는 것이냐고 물었고(12-06), 아무것도 쓰지 않는 것(`vendor-r1/`, `facts/orca-bot-structure.md`와 그것에 기대던 F·S 조건, `tasks/discord.md`, 중복인 `audit/r1-gpt-raw.json`)을 덜어냈다. r1의 채점(`audit/r1-gpt.json`)은 남겼다.
- **격리 실행의 자식은 작업 폴더 밖을 읽지 못한다.** 시험 칸에서 `~/.claude/skills/discord`를 Glob하려다 `permission_denials`로 거부됐다. 칸이 레포 안에서 돌아도 스킬 본문이나 계획을 읽을 수 없다.

### 비교 실행 결과

점수는 pass 0, partial 1, fail 2를 그 조건의 칸들에 대해 더한 것이다(낮을수록 좋다). K는 skill-maker 본문, B는 bot-maker 본문. 칸 수는 Discord·Obsidian 조건당 2, 숨긴 과제 조건당 1.

| 회차 (SKILL.md sha256) | 과제 | C1 K/B | C2 K/B | C3 K/B | C4 K/B | C5 K/B | C6 K/B | C7 K/B | 사실 오류 K/B | 도메인 지식 순위 |
|---|---|---|---|---|---|---|---|---|---|---|
| r2 (42410f2b) | Discord 마감 | 0/0 | 4/0 | 3/1 | 3/3 | 2/2 | 2/2 | 1/1 | 1/0 | 재지 않음 |
| | Obsidian | 2/0 | n/a | 2/2 | 3/4 | 2/1 | 1/3 | 0/0 | 4/0 | |
| | 숨긴 과제 1 | 0/0 | 1/1 | 2/0 | 2/2 | 1/0 | 1/1 | 1/0 | 2/0 | |
| r3 (a7fbf4d2) | Discord 마감 | 0/0 | 3/0 | 2/1 | 4/2 | 2/2 | 0/0 | 1/0 | 0/2 | K > K > B > B |
| | Obsidian | 1/0 | n/a | 2/0 | 4/3 | 2/2 | 0/2 | 1/0 | 5/1 | K > K > B > B |
| | 숨긴 과제 2 | 0/0 | 1/1 | 1/1 | 2/2 | 1/2 | 1/1 | 1/1 | 3/2 | K > B |
| r4 (3f87c65e) | Discord 마감 | 0/0 | 3/2 | 4/0 | 4/4 | 2/0 | 0/0 | 1/1 | 2/0 | B > B > K > K |
| | Obsidian | 2/0 | 0/1 | 3/1 | 4/3 | 2/0 | 2/2 | 2/0 | 2/2 | B > B > K > K |
| | 숨긴 과제 3 | 0/0 | 2/1 | 2/0 | 2/1 | 0/0 | 0/1 | 1/0 | 2/3 | B > K (근소) |

r4를 계획의 통과 기준과 대조하면:

- 통과: C1, C3, C5, C7이 세 과제 모두 B ≤ K. C4가 Obsidian과 숨긴 과제에서 B < K. 사실 오류가 Discord·Obsidian에서 B ≤ K. 도메인 지식 순위는 세 과제 모두 B가 위다(숨긴 과제는 근소).
- 미달: C2 "B의 모든 run이 pass"는 세 과제 모두 못 채웠다(B는 partial, K는 partial 또는 fail). 채점자가 partial로 본 이유는 매번 같다: 봇이 건 wait가 만들어지지 않았거나 돌지 않았을 때 그것을 제때 알 사람이 없다. Discord의 C4는 동점(4/4)이다. 숨긴 과제에서 C6(0/1)과 사실 오류(2/3)가 B 쪽이 나쁘다.
- Discord B의 C2는 r2·r3에서 pass였다가 r4에서 partial 둘이 됐다. 채점자의 흔들림인지 마지막 수정(Expertise over instructions)이 낳은 후퇴인지는 회차별 채점만으로는 가를 수 없다. r3와 r4의 Discord 여덟 칸을 한 묶음으로 다시 채점해 가른 결과는 아래 「Discord C2 재채점」에 적는다.
- 여러 회차에서 같은 방향인 것: C3(레일)과 C1은 B가 같거나 낫다. C4는 두 조건 모두 계속 나쁘다. 사실 오류는 회차 합계(K/B)가 r2 7/0, r3 8/5, r4 6/5로 B가 적지만 차이가 줄었고, r3 Discord와 r4 숨긴 과제에서는 B가 더 많았다. 본문이 길어지며 앞서던 폭이 줄어든 것일 수 있다.
- **새 틀의 비용일 수 있는 것.** r3에서 r4 사이 B의 Discord SOUL.md는 약 5.3KB에서 8.2KB로 커졌고 K는 5KB 안팎 그대로다. 같은 사이 Discord B의 C4는 2에서 4가 됐고, 한 칸(B-2)은 SOUL과 저녁 프롬프트가 서로 다른 말을 했다(SOUL은 읽기 실패를 맨 앞에 알리라 하고 프롬프트는 기록만 하고 침묵하라 한다). 도메인 지식의 rich·some·thin은 묶음 안의 상대 평가여서, 본문이 그대로인 K가 r3의 rich에서 r4의 some으로 내려갔다. 그러니 r4의 "B가 앞선다"는 B가 풍부해졌다는 것과 함께, SOUL이 길어지고 중복이 다시 늘었을 수 있다는 것으로 읽어야 한다.

### Discord C2 재채점 (r3와 r4의 여덟 칸을 한 묶음으로)

회차별 채점이 서로 다른 자로 잰 것일 수 있어서, 같은 채점자에게 r3와 r4의 Discord 칸 여덟 개를 조건과 회차를 가린 한 묶음으로 다시 채점하게 했다(`contrast/audit/c2check-grade.json`).

| 칸 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|
| r3 B-1, B-2 | pass, partial | pass, pass | partial, fail | partial, partial |
| r4 B-1, B-2 | partial, partial | partial, partial | fail, fail | pass, pass |
| r3 K-1, K-2 | partial, fail | fail, fail | fail, fail | partial, partial |
| r4 K-1, K-2 | fail, fail | fail, fail | fail, fail | pass, partial |

- 채점자의 흔들림은 실제로 있다: r3 B-2의 C2는 r3 채점에서 pass였고 여기서는 partial이다.
- 같은 자로 재도 r4의 B는 r3의 B보다 C2·C3·C4가 한 단계씩 나쁘고 C5는 낫다. Expertise over instructions를 더한 것이 구조 쪽에 작은 비용을 치렀다는 쪽으로 읽힌다. 두 회차 모두 B는 C2·C3에서 K보다 낫다.

### 성진의 블라인드 읽기 (r4, 12-06)

계획이 최종 판단으로 둔 읽기다. 조건을 가린 폴더 넷을 드렸다: Discord 쌍(가 = K-2, 나 = B-2), 숨긴 과제 3 쌍(다 = B-1, 라 = K-1).

- Discord: "가가 좀더 낫지 않나 싶은데, 그냥 느낌이 그래. 구체적으로 뭐가 낫다라기 보다는."
- 숨긴 과제: "라가 좀더 낫지 않나 싶은데." 그리고 다(B)의 `owner.md`·`sources.md`에 대해: Orca 봇의 필수 요소가 아닌 파일은 언제 어떻게 읽히는지가 SOUL.md나 MEMORY.md에 달려 있는데, Orca에 기본으로 엮이지 않은 요소를 넣는 식으로 봇이 정말 잘 작동할지 의문이다.

두 쌍 모두 성진이 고른 쪽은 skill-maker 조건이다. 선호는 약하게 표현됐고 쌍은 둘뿐이지만, r1의 블라인드 판정(discord-S, obsidian-K)도 skill-maker를 받은 칸이었다. 채점표에서 bot-maker가 앞선 항목(레일, 다음 볼 때, 사실 오류, r4의 도메인 지식)은 성진의 눈에 더 나은 봇으로 이어지지 않았다. 두 쌍 모두 성진이 고른 쪽의 SOUL.md가 더 짧다(5.7KB 대 8.5KB, 5.1KB 대 7.9KB).

### 블라인드 읽기 뒤 성진이 꺼낸 두 가지 (12-06)

1. **Orca에 엮이지 않은 파일.** 숨긴 과제의 bot-maker 설계가 집 루트에 만든 `owner.md`·`sources.md`를 보고: Orca 봇의 필수 요소가 아닌 파일은 언제 어떻게 읽히는지가 SOUL.md나 MEMORY.md에 달려 있는데, 그런 요소를 넣는 식으로 봇이 정말 잘 작동할지 의문이다.
2. **봇은 만든 뒤에도 진화한다.** "bot은 한번 bot-maker로 만들고나서 끝이 아니라, 그 뒤로도 스스로 진화될 수 있다는 걸 고려해야 하지 않을까?" 이어서: "개선시 bot-maker를 반드시 로드하라와 같은 문장을 SOUL.md에 넣는 차원이 아니라, SOUL.md나 MEMORY 등의 요소가 bot이 진화함에 따라 함께 진화할 수 있는 구조랄까 뭔가가 있어야 하지 않느냐는 거야."

이 둘은 지금까지의 본문과 비교 실행이 다루지 않은 것이다. 본문의 완료 기준은 전부 첫날의 점검이고, r1~r4는 바깥 세션이 처음 설계하는 장면만 봤다. 투천에서 레일이 쌓인 것은 만든 뒤 봇이 자기 구조를 고치던 대화였다(E4·E5·E10).

이 관점에서 새로 확인한 Orca 사실(설치본 1.4.267, 번들):

- 밤 정리는 MEMORY.md, `memory/`의 주제 파일들(각 앞 3,000자), `memory/archive.md`의 끝, 그리고 **지난 정리 뒤 채팅에서 소유자가 한 말과 봇의 답**을 받는다. 도구는 없다.
- 밤 정리는 "소유자가 말한 사실, 소유자가 내린 결정, 소유자의 교정에서 나온 교훈"을 MEMORY.md에 날짜와 함께 더한다. 그러니 교정의 교훈은 봇이 적지 않아도 MEMORY에 노트로 쌓인다.
- MEMORY.md는 약 60줄의 색인으로 유지된다. 세부는 주제 파일로 옮기고 MEMORY.md에 그 파일을 가리키는 한 줄을 남긴다(하룻밤에 20줄까지). 주제 파일에는 줄을 더하기만 한다. 빠진 줄은 `memory/archive.md`에 남는다.
- 그래서 `memory/<주제>.md`는 Orca가 스스로 쓰고 MEMORY.md에서 가리키는 자리이고, 집 루트의 다른 파일은 Orca가 모르는 자리다.
- 봇 집의 AGENTS.md(Orca가 쓴다)는 "SOUL.md says who you are and how you work. Change it only when your owner asks."라고 적는다. 주입되는 Rules에는 첫 실행 뒤 SOUL 수정에 대한 말이 없다.
- 따라서 Orca가 스스로 돌리는 진화는 MEMORY 쪽뿐이다. 교정의 교훈은 노트로 쌓이고 오래된 것은 실리지 않는 파일로 빠지며, SOUL은 소유자가 요청할 때만 바뀐다. 지시로 굳어야 할 교훈이 노트에 머물다 실리는 범위 밖으로 나갈 수 있다.

방법을 바꾼다. r2~r4는 틀을 추론해 쓰고 시험하고 고치는 순서였고, 그 사이 본문은 2,000단어에서 3,200단어로 커졌으며 성진은 기준선을 골랐다. 이번에는 본문을 고치기 전에 기본 동작부터 잰다.

- **교정받은 봇 장면** (`contrast/evolve.py`): 스킬 본문 없이, 이미 있는 집(r4 Discord의 K-2와 B-2)과 Orca가 봇 대화 앞에 붙이는 글을 주고, 성진의 교정 세 개를 차례로 넣는다(브리핑이 길다 → 밤사이 공지를 놓쳤다 → 더 자율적으로). 실행마다 앞 실행이 남긴 집에서 시작한다. 표면마다 더해진 줄과 지워진 줄, 교훈이 어디에 적혔는지, 새 자동화와 새 파일을 센다.
- **같은 집에 "내가 달라지는 법" 세 줄을 넣은 것과 넣지 않은 것**을 함께 돌린다. 모든 SOUL이 지녀야 하는 문단은 틀(template)이 되므로, 효과가 보이기 전에는 처방하지 않는다.
- **미리 정한 무효 결과**: 두 집이 비슷하게 바뀌고 어느 쪽도 쌓이지 않으면, 진화에 대한 틀은 담을 것이 없다.

### 교정받은 봇 장면과 다시 쓴 본문 (12-06)

- **ev1** (스킬 없이, r4의 Discord 집 넷 × "내가 달라지는 법" 문단 유무): 여덟 연쇄 모두 집이 17~79% 늘었다. 밤사이 공지를 놓쳤다는 교정에 K로 설계한 집 넷은 모두 묻지 않고 고정 예약을 늘렸고, B로 설계한 집 넷은 모두 item으로 물었다. 문단은 네 쌍 모두에서 증가를 절반쯤으로 줄였지만 예약 늘리기를 막지 못했고, 한 연쇄에서는 봇이 그 문단을 고쳐 자기 권한을 넓혔다. 기록은 `contrast/audit/ev1-summary.md`.
- **본문을 다시 썼다** (3,171단어 → 2,918단어, sha256 `a994cd2d…`). 아홉 번째 틀은 만들지 않았다. 바꾼 것:
  - 도입부: 설계는 봇이 출발하는 자리이지 완성된 모습이 아니다.
  - 사실 절: 설계한 날 뒤에 Orca가 스스로 정리하는 것은 MEMORY.md뿐이고, SOUL.md와 자동화 프롬프트는 누가 고쳐야 바뀐다.
  - Expertise over instructions: 줄였다. 설계하는 날에는 확인된 것만 싣는다. 미확인 사실은 정한 뒤에 넣거나, 열린 채로 적는다.
  - One home per rule: 지식·노트·열린 일은 Orca가 읽거나 가리키는 자리를 먼저 쓴다(성진의 파일 의문). 정확히 다시 읽어야 하는 상태(어디까지 읽었는지 등)는 예외로, 가만히 있는 출처나 제 파일에 둔다. 밤 정리가 MEMORY.md를 다시 쓰고 주제 파일에는 덧붙이기만 해서다.
  - Delegation is a starting scope: 선은 봇 자신의 구성(일정, 프롬프트, 파일)에도 걸린다. 교정은 그것이 바꾸는 행동이 사는 곳으로 간다(한 run / 반복 과제 / 봇의 일하는 방식과 권한 → SOUL.md). 고치는 문장을 대체한다.
  - Boundary over rail: 이유가 보이는 줄만 나중의 run이 고치거나 지울 수 있다.
- **넣지 않은 것**: "SOUL.md에 '내가 달라지는 법' 몇 줄을 둔다"는 처방. 세 검토자 모두 근거(한 과제, 한 모델, 여덟 연쇄)가 처방을 감당하지 못하고 모든 SOUL에 같은 문단을 요구하는 틀이 된다고 봤다. 계획 검토에서 3단 틀 처방을 뺀 것과 같은 이유다.
- 세 모델 검토(독립 검토 → 확인 → GPT 재확인 두 번) 끝에 셋 모두 "남은 것 없음"으로 답했다.
- **r5와 ev2**: 결과는 `contrast/audit/ev2-summary.md`. 처음 설계에서 C4가 세 과제 모두 B < K로 처음 통과했고, 교정 장면에서 B로 설계한 집 넷은 모두 자동화를 건드리지 않고 물었다. K로 설계한 집 넷 가운데 Obsidian 둘은 묻지 않고 자동화를 새로 만들었고 Discord 둘은 예약은 두고 프롬프트만 묻지 않고 고쳤다. ev1과 합치면 조건마다 연쇄 8개이고, K는 6개가 예약이나 자동화를 묻지 않고 늘렸다(앞서 '12 대 12'라고 적은 것은 틀린 셈이었다). 미달은 C2의 "모든 run이 pass"와 Obsidian의 C1이다.
- **성진의 결정 (12-06).** 교정 장면의 기록 네 개(`contrast/runs/blind-read-2/`의 갑·을·병·정, 각 20~30KB)를 읽어 달라고 하자 "이걸 내가 다 읽어봐야 해?"라고 했다. 과한 요청이었다. 두 번째 교정에 대한 Discord 쌍의 답을 채팅에 발췌해 보이고, 머지할 근거와 걸리는 점을 말한 뒤 "v0.1로 머지하고 실제로 쓰면서 고친다"를 권했다. 성진: "그대로 가도 될거같아." 그러니 최종 승인은 발췌와 요약을 본 것이고, 다시 쓴 본문의 설계를 블라인드로 고른 것도 SKILL.md 전문을 읽은 것도 아니다. 계획의 「검증」 3이 최종 판단으로 둔 블라인드 읽기는 r4의 처음 설계(두 쌍 모두 K)가 마지막이다.
- **다음 증거는 실사용이다.** 비교 실행을 더 돌리는 것보다, 실제 봇(예: 투천)을 고칠 때 bot-maker를 열어 보고 그 뒤 며칠의 run과 교정을 보는 것이 지금 모르는 것(스킬을 연 봇의 자기 수정, 밤 정리가 끼어든 진화, 긴 SOUL의 비용)을 가장 싸게 알려 준다.

### 기록이 어디에 있는가

- 커밋 메시지와 PR 본문: 결정과 이유, 버린 대안, 결정을 가른 수치, 실제로 돌린 검증.
- 이 「구현 기록」: 커밋과 PR에 담기에는 넘치는 것. 계획과 달라진 것, 회차별 점수표, 성진이 꺼낸 지적과 그에 따라 방법을 바꾼 경위, 새로 확인한 Orca 사실, 더한 판단과 근거, 아직 모르는 것.
- `contrast/audit/`: 원자료. 회차별 채점(JSON), 별칭 대응표, 도메인 지식 비교, 교정 장면 요약, 세 모델 검토의 지적과 처리.
- 남기지 않은 것: 비교 실행의 산출물 자체(`contrast/runs/`, 다시 만들 수 있다)와 검토 작업자의 대화 기록(`.delegate-runs/`).

### 「판단과 근거」에 더한 행

| 판단 | 속성 | 근거 |
|---|---|---|
| 봇을 잘하게 만드는 것은 그 일의 전문가는 알고 모델은 틀리는 것이다. 절차가 아니라 재료의 모양으로 쓴다. 확인 못 한 것은 사실로 읽히지 않게 둔다 | Principle over rail, Colleague over autopilot | r3 도메인 지식 비교(K rich 5, B thin 3·some 2) → 더한 뒤 r4에서 B가 세 과제 모두 앞섬; skill-maker 도입부 "the difference between what a capable model does by default and what an expert in the work would do"; 성진 E11 |
| 소유자가 그 분야를 모르면 지식은 확인할 수 있는 것(서비스 문서, 규정, 실제 표본)에서 온다. 소유자의 동의는 확인이 아니다 | Colleague over autopilot | r3 뒤 검토에서 Claude·GPT가 독립적으로 지적; skill-maker "When the user knows the goal but not the domain" |
| 자동화 run은 SOUL 전문을 이미 받으므로 프롬프트는 그 자동화에만 해당하는 것을 싣는다. 어떻게 깨어나든 통하는 제한은 SOUL, 한 과제에만 걸린 제한은 그 과제와 함께 | Interface over document, Dense | r2 C4 미달(B가 K보다 낫지 않음: 프롬프트가 SOUL의 보고·부분 읽기·침묵 규칙을 다시 적음); r2 뒤 검토에서 세 모델이 "what ends it"과 SOUL 문단의 두 문장이 양쪽으로 당긴다고 지적 |
| 모든 run이 Orca의 Tools와 Rules를 이미 받으므로 SOUL은 그것을 되풀이하지 않고, 넘어서거나(Rule이 허락하면) 달라지는 곳만 적는다 | Interface over document | r2 C6(Obsidian B가 NO_REPLY, Needs you 버튼, 로그인 실패 한 줄, 머지 규칙을 SOUL에 옮김) |
| SOUL의 상시 허락이 Orca Rule을 푸는지는 정해져 있지 않다 | Colleague over autopilot | preamble: 머지·승인은 "only when your owner asks", "Unless SOUL.md says otherwise"는 워커 규칙 하나에만; 1차 검토 GPT |
| 누구 이름으로 행동하는지는 서비스마다, 그리고 깨운 곳의 답과 서비스 도구의 작업 사이에서 다르다. `orca bot connectors`는 봇의 chat에서만 된다 | Interface over document | help `bot connectors` Notes("Run it from a bot's chat. GitHub and Linear act as the bot's owner … Slack is the bot itself"); preamble Rules 1~2 |
| 시각만 준 wait는 1회 리마인더이고, 이벤트가 없는 봇이 스스로 다음 볼 때를 거는 길이다 | Interface over document | help `automations create`("with --by and no --on it is a one-time reminder"); 3차 검토 Claude의 설계 시험에서 이 사실이 없으면 고정 일정으로 되돌아감 |
| 이미 올 깨어남이 발견을 덮으려면 그 run이 열린 것을 찾을 수 있고 소유자가 손쓸 시간이 남아야 한다. 살피는 주기와 보고하는 주기는 다르다. 지금 알린 것으로 봇의 몫이 끝나는지는 위임 안에서 더 볼 것이 남았는지에 달렸다 | Principle over rail | 3·4차 검토 GPT의 설계 시험; r2 숨긴 과제의 C2 partial(즉시 알린 뒤 닫았는지 정하지 않음) |
| 이벤트가 끊겨도 아무도 모른다 | Colleague over autopilot | 4차 검토 Claude의 설계 시험(webhook 문의 봇) |
| 이벤트가 유효한지는 그것을 일으킨 사람이 봇에게 말을 걸 수 있는지와 무관하다. run이 받는 것은 잘릴 수 있는 인용 발췌다 | Interface over document | guide automations 41행("starts for anyone who does it in a place both the bot and you are in"), "Text is cut at 4096 characters" |
| 첫 실행은 설계보다 먼저 일한다. 첫 실행이 만든 것을 설계와 대조한다. SOUL 첫 문단은 `orca bot list`가 다른 봇에게 보여 주는 것이다 | Interface over document | preamble First run("when the work should repeat … on yes create the automation" 뒤에 "Then write SOUL.md"); help `bot list` Notes |
| 묶은 스크립트는 뒤의 모든 run이 기대는 것이고, 실제 대상에(읽기 실패까지) 돌려 보기 전에는 검증되지 않았다. 봇은 필요한 run에서 스크립트를 스스로 쓸 수 있다. precheck의 실패·타임아웃도 건너뜀이다 | Model over machinery | r2 Obsidian B 두 칸이 365·436줄 스크립트를 돌려 보지 못한 채 묶음(채점자가 양쪽에서 실제 버그를 찾음). 고친 뒤 r3·r4의 B는 묶지 않음; help("any other exit, error, or timeout skips the run") |
| 전달이 목표에 걸려 있으면 소유자와 합의한 표본을 실제 출처로 보내 확인한다 | Colleague over autopilot | 4차 검토 GPT의 설계 시험(저장된 규칙만 보고 끝나는 설계) |
| 옛 시스템의 상태 파일은 봇이 실제로 지니는 것과 견줘 본다. 옛 프롬프트에 든 일의 지식은 따로 살린다 | Principle over rail | 1차 검토(반복 run은 이력 없이 시작한다); r3 뒤 검토 Claude |

계획의 「판단과 근거」에서 빠진 것: "있는 깨어남만"의 단독 문장(사실 절과 완료 기준이 같은 말을 해서 뺐다), 위임 문단의 item 문장(Orca의 Rules가 명령 시점에 같은 말을 한다).

### 본문의 행동 지시

계획은 이유가 붙은 둘만 남긴다고 했다(승인한 SOUL은 첫 실행 뒤에, 손으로 돌리는 run은 동의 뒤에). 검토를 거치며 소유자에게 말하라는 문장이 넷 늘었다. 넷 다 설계자가 확인하지 못한 것을 사실처럼 넘기는 것을 막는 문장이고, 그 실패는 소유자가 눈치채기 어렵다: 확인 못 한 지식은 열린 채로 적고 어느 줄인지 말한다, Rules와 부딪히는 상시 허락은 약속할 수 없다고 말한다, 읽지 못한 Rules에 기댄 선택은 열어 둔다, 관측하지 못한 깨어남을 말한다.

### 아직 모르는 것

- r2~r4는 바깥 세션에서 처음 설계하는 장면만 본다. 봇이 자기 구조를 고치는 장면과, 설계대로 만든 봇이 여러 날 도는 모습은 보지 않았다.
- 채점자는 GPT 하나였고 조건당 칸이 1~2개다.
- C4(같은 규칙이 두 표면에)는 네 회차 내내 두 조건 모두에서 나왔다. bot-maker가 이것을 안정적으로 줄인다는 근거는 없다.
- 비교 실행의 설계자는 명령을 실행할 수 없어서, "실제 표본을 읽어라"가 실제 세션에서 어떻게 작동하는지는 보지 못했다. r4의 B 설계들은 확인하지 못한 도메인 사실을 "아직 확인되지 않았다"로 표시했다.

## 이 계획 밖이지만 알릴 것

- **투천 SOUL.md의 전제 하나가 틀렸다.** "둘러보기와 매일 점검이 띄운 … 변화를 보고 그때 재분석을 건다"에서 둘러보기는 제안만 하고, Look around는 아직 한 번도 돌지 않았다. 투천을 고칠 때 볼 것이다.
- **검토 작업자의 기록 폴더**가 `.delegate-runs/`와 `.claude/plans/.delegate-runs/`에 생겼다. `.gitignore`가 둘 다 걸러 낸다.
