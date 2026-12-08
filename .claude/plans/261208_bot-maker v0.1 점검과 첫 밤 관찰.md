# bot-maker v0.1 점검과 첫 밤 관찰

## Context

`bot-maker`(`.claude/skills/bot-maker/SKILL.md`, v0.1.0, 2026-12-06 머지)는 Orca 봇을 소유자와 함께 설계할 때 Claude가 가져오는 판단을 담은 스킬이다. 성진은 2026-12-08에 특별한 사건 없이 정기 점검으로 개선할 곳이 있는지 함께 논의하자고 했고, 본문 수정보다 봇에 대한 자기 생각이 말로 서 있는지를 먼저 보고 싶어 했다.

점검의 결론은 **SKILL.md를 고치지 않는다**이다. 근거는 둘이다. 성진이 전문을 처음으로 통째로 읽고 걸리는 곳이 없다고 했다. v0.1 뒤 처음 생긴 실사용 증거(투천의 2026-12-07 첫 밤)에서 본문에 없는 사실이 나왔지만, 성진이 하룻밤으로는 이르다고 보고 며칠 더 지켜보기로 했다.

그래서 구현할 변경은 README 한 곳이다. README 5절의 "What this does and does not show"는 여러 날의 관찰이 없다는 한계만 적고 있다. 여기에 한 밤의 사례를 보태고, 전문 승인 사실을 적는다. 이 계획 파일이 점검의 기록이고, README 변경과 같은 PR에 넣는다. 구현 세션은 이 대화를 모른다.

## 장부

### 성진의 결정 (2026-12-08)

| 결정 | 메모 |
|---|---|
| 봇은 "협업의 박자가 느려진 동료"다. 자율 에이전트나 위임받은 대리인이 아니다 | 본문의 중심 문장과 틀은 그대로 둔다 |
| "역량 = 지식과 도구"의 도구는 특정한 것을 가리킨 말이 아니다 | 도구에 관한 판단은 실사용에서 실제 문제가 보일 때만 다룬다. 첫 밤에는 보이지 않았다 |
| 사용 한도와 "시작하지 못한 예약 실행"은 본문에 넣지 않고 **며칠 더 지켜본다** | 다시 열 조건: 투천이 한 주(12/7~12/11) 돈 뒤, 또는 같은 일이 다시 났을 때. 그때의 출발점은 아래 「보류한 후보」다 |
| 봇의 자기수정은 **홈이 받친다**. 설명문은 그대로 둔다 | 봇이 작은 수정마다 bot-maker를 열기를 기대하지 않는다. 전역 CLAUDE.md에 항목을 더하지 않는다(12-06 결정 유지) |
| SKILL.md 전문을 한국어 읽기용 판으로 읽었고 **걸리는 곳이 없다** | v0.1은 발췌와 요약으로 승인됐었다. 읽기용 판은 내가 문단 [0]~[26]으로 옮긴 번역이다. 승인은 그 번역을 읽고 한 것이라, 오역이 있었다면 그 문단의 문제는 가려졌을 수 있다. 번역은 본문의 두 번째 사본이 되므로 레포에 두지 않았다 |

### 성진의 생각과 본문을 견준 결과

성진의 문장("지능은 그대로 두고 역량을 얹는다, 봇은 비동기로 판단하고 행동한다, 홈과 웨이크를 설계한다")은 본문과 어긋나지 않는다. 빠진 것은 하나다. 본문은 홈과 웨이크에 더해 **위임**(혼자 어디까지 하고 그 선을 어떻게 옮기는가)을 셋째 다리로 둔다. 물을 수 없는 실행에는 지식만으로는 부족하고 "여기까지는 혼자 끝낸다"는 선이 있어야 하므로, 비동기가 실제로 요구하는 것이 이것이다. 성진에게 아래처럼 정리해 전했고 성진은 "박자가 느려진 동료"를 골랐다.

> 스킬은 사람이 옆에 있는 세션에 전문가의 판단을 얹고, 봇은 같은 판단을 사람이 다음 날에야 볼 실행에 얹는다. 그래서 봇은 셋을 더 정한다: 매 실행이 무엇을 읽는가(홈), 무엇이 깨우고 다음 볼 때를 누가 정하는가(웨이크), 혼자 어디까지 하는가(위임).

### 확인한 사실 (출처)

- bot-maker 본문은 Skill Maker 레포 커밋 `91bda6a`의 skill-maker에서 옮겨 왔고, 지금 설치된 skill-maker는 그 커밋과 본문이 같다(작업 트리의 차이는 frontmatter의 `disable-model-invocation: true` 삭제뿐). 출처: `git -C "/Users/seongjin/Coding/Skill Maker" diff`. skill-maker 쪽이 움직여서 생긴 어긋남은 없다.
- 블라인드 읽기 두 번(r1, r4) 모두 성진은 skill-maker 쪽 설계를 골랐고, 그 뒤 다시 쓴 지금 본문은 블라인드로 읽히지 않았다. 출처: `.claude/plans/261206_bot-maker 스킬 계획.md` 「구현 기록」.
- Orca의 번들 가이드(`orca skills get orca-cli --reference bots|automations`)에는 사용 한도나 동시 실행에 관한 말이 없다. 출처: 두 가이드를 `limit|usage|quota|concurr`로 grep, 2026-12-08, Orca 1.4.267.
- `claude plugin validate --strict .claude/skills`는 2026-12-08에 exit 0이다.

### 첫 밤 관찰 (투천, 2026-12-07 22:30 ~ 12-08 06:39 KST)

출처는 봇 대화 기록 `~/.claude/projects/-Users-seongjin--orca-bots-bot/<id>.jsonl`(시각은 UTC), 투천 홈(`~/.orca/bots/bot/`)의 git과 파일, `orca automations runs --id <id> --json`이다. 조사 에이전트가 찾았고, 나와 독립 검토자(GPT)가 기록에서 다시 확인했다. 확인하지 못한 것은 그렇다고 적는다.

이 밤은 온전히 무인이 아니었다. 성진은 22:53 KST 무렵 항목 셋에 답했고 23:05까지 Home Chat을 했다.

기록 배정: 장전 `f32cd4e8…`, 넘긴 재분석 넷 `8522371e…`(MACRO)·`2d81226c…`(NBIS)·`6da7b9e3…`(BE)·`2536ae10…`(COHR), Home Chat `8e7ca6b3…`, 장중 `16a0f088…`, 밤 정리 `2f242bf2…`, 장후 `4b243617…`.

틀이 통한 곳:
- 장중이 실패한 뒤 새 예약이나 자동화를 더하지 않았다(`orca automations list`의 자동화는 설계 때의 셋 그대로다). 장후는 `intraday.md`가 없는 것을 보고(12-07T21:30Z 무렵) 대화 기록에서 한도 오류를 찾았고(21:32:37Z), 교훈을 SOUL이 정한 자리(`automations/macro-daily.md`)에 넣었다. 바꾼 설정과 이유를 장후 요약(21:39:10Z)에 실었다.
- 누구의 요청도 없이 한 머지는 둘이다. #16(장전의 MACRO 점검, 13:38:08Z)과 #17(판단이 그대로인 MACRO 재분석, 13:44:35Z). 둘 다 투천 `SOUL.md`가 "머지도 둘은 내가 한다"로 적은 경우다. 판단이 바뀐 #18~#20은 항목 8·7·9로 물었고 성진이 답한 뒤 머지됐다.
- 장전이 일회성 깨우기가 필요한지 판단해 `runs/2026-12-07/plan.md` 37행에 "없음"과 이유를 남겼다.

본문에 없는 사실(보류):
- 장중 실행은 12-07T15:30:03Z에 "You've hit your 5-hour limit · resets 1am (Asia/Seoul)" 한 줄로 끝났고, Orca 실행 이력의 상태는 `dispatch_failed`("The agent hit its session limit.")다. 같은 문구와 같은 리셋 시각이 성진의 다른 세션(`~/.claude/projects/-Users-seongjin-Coding-motion-graphic/58119189…`)에 15:10:28Z와 15:12:24Z에 먼저 있다. 이 설치에서 봇과 성진의 세션이 한 한도를 함께 쓴다는 해석과 맞는다. 모든 Claude Code 봇이 그런지, 남은 양을 볼 방법이 정말 없는지는 이 관찰이 보여 주지 않는다.
- 장중 실행의 채팅은 만들어졌지만 봇의 답이 없었다(장후가 21:30Z에 부른 `orca bot chats`에 "장중 점검 run 1"이 last asked만 있고 last said가 없다). 실행 이력에 장중 실행은 한 건이라, 한도가 풀린 뒤(01:00 KST) 다시 돈 흔적이 없다. Orca 앱이 성진에게 무엇을 보였는지, 성진이 실패를 실제로 언제 알았는지는 확인하지 못했다.
- 장후가 실패를 찾은 것은 약 6시간 뒤다(15:30:03Z → 21:32:37Z). 투천 설계가 실패한 실행의 독자로 정한 것은 다음 장전이고, 예정대로면 22시간 뒤다. `automations/postclose.md`는 `plan.md`와 `intraday.md`를 대조하라고 하지만, 그 파일이 없을 때 실행 이력을 보라는 말이나 누구에게 언제 알릴지는 없다.
- 장후는 원인을 자기가 넘긴 재분석 넷으로 단정해 프롬프트 파일을 고쳤다가(홈 커밋 `a3d6531`, 21:36:27Z) 2분 23초 뒤 "원인이 넘김인지는 확인 못 함"으로 고쳤다(`4501ac3`, 21:38:50Z). 남은 문장은 SOUL에 이미 있는 사용량 사실을 프롬프트 파일에서 되풀이하고 그 밤의 날짜와 시각을 담는다. 조사 에이전트는 두 번 다 advisor 호출 직후에 방향이 바뀌었다고 보고했다(추측. advisor 내용은 읽을 수 없다).
- 본문 대조: Reader over record는 기다리던 wait나 이벤트가 오지 않는 경우를 말하고, 스크립트 문단 끝은 precheck가 **건너뛴** 실행이 실행 이력에만 보인다고 말한다. 이번 것은 셋째 종류다. 예약도 걸렸고 채팅도 생겼는데 `dispatch_failed`로 일이 진행되지 않았다.

스킬의 문제가 아니라고 봤거나, 지켜볼 것:
- 봇 기록 전체에서 Skill 호출은 invest 8, ultra-search 5, delegate 3, skill-maker 3, bot-maker 0이다. 장후의 스킬 목록에는 bot-maker가 설명문과 함께 보였다. 성진의 결정대로 홈이 받치게 둔다.
- 밤 정리(`2f242bf2…`, 12-07T18:00Z)는 도구 없이 돌고, 입력은 MEMORY·주제 파일·archive와 채팅의 소유자 문장 및 봇의 답이다. SOUL은 컨텍스트에 있다. 레포에 이미 반영된(`c3be4d4`) "AAOI는 보유 종목이 아니다"를 MEMORY.md에 한 줄로 넣었다. 본문 「What a bot is made of」의 서술과 어긋나지 않는다. 다만 자동 메모가 바뀔 수 있는 바깥 원본의 사본을 만든 첫 사례다. 본문의 밤 정리 설명과 One home per rule이 이 경우까지 안내하는지는 지켜본다. 그 전날(12-06T18:00Z, `6ed0d45f…`)의 밤 정리는 빈 MEMORY.md를 돌려줬고, 자세히 본 것은 12-07의 한 건이다.
- 답을 받아 #19를 머지한 재분석(13:53Z)이 `runs/2026-12-07/plan.md`를 고치지 않아, 44행이 "성진 답 대기"인 채 남았다. Live over copied는 상태에 대해 무엇을 읽을지를 적으라고 하지만, 다른 실행이 이미 써 둔 인계 파일을 무효로 만들 때 누가 고치는지, 어느 원본을 다시 확인하는지는 말하지 않는다. 투천의 SOUL과 `macro-daily.md`는 장중과 장후가 `plan.md`를 기준으로 읽게 한다. 한 번뿐이라 지켜본다.

### 보류한 후보 (다시 열 때의 출발점)

이번에 넣지 않는다. 다시 열 조건이 차면 여기서 시작하되, 그때의 증거로 다시 판단한다.

| 후보 | 속성 (skill-maker) | 근거 | 다시 열 때 확인할 것 |
|---|---|---|---|
| 사실 절에 한 문장: 봇의 실행이 소유자 자신의 세션, 그리고 봇이 시작한 다른 대화와 같은 사용 한도를 쓴다 | Principle over rail(모델이 볼 수 없는 사실), Interface over document(남이 가진 도구의 인터페이스가 말하지 않는 것은 스킬에 남는다) | 위 「본문에 없는 사실」. Orca 가이드에 없음 | 같은 일이 다시 났는가. 이 설치만의 일인가(계정 구성). 실행이 남은 양을 볼 방법이 정말 없는가. 봇이 원인을 또 자기 안에서만 찾았는가 |
| Reader over record를 "시작됐지만 일이 진행되지 않은 예약 실행"까지 넓히고, 스크립트 문단 끝의 "건너뛴 실행은 실행 이력에만 보인다"와 한 자리에 모은다 | Dense(같은 종류의 사실이 두 곳에 나뉘어 있다) | `dispatch_failed`를 약 6시간 뒤 다른 실행이 찾았다 | 12/8 장전이 `dispatch_failed`를 브리핑에 실었는가. Orca 앱이 실패를 소유자에게 보여 주는가. Orca가 한도가 풀린 뒤 다시 돌리는가(`missedRunPolicy`). 건너뜀과 `dispatch_failed`를 구별해 적는가 |

넣을 때 걸리는 것:
- 둘 다 Orca에 관한 서술이다. `CONTRIBUTING.md` 2절은 출처로 `--help`, Orca의 가이드, 봇 대화 앞에 붙는 글을 꼽는다. 관찰한 실행 기록은 그 목록에 없다. 그러니 넣으려면 그 목록 가운데 하나에서 출처를 찾거나, 관찰 기록을 출처로 받아들일지를 성진과 먼저 정한다.
- 오타를 넘는 본문 변경이므로 `CONTRIBUTING.md` 3절의 비교 실행을 거친다.
- 본문이 길어진 회차(r3→r4)에 중복이 늘었고 성진이 짧은 설계를 골랐다. 넣는다면 합쳐서 순증을 줄인다.

내가 읽으면서 약하다고 본 곳도 적어 둔다. 성진은 읽고도 걸리지 않는다고 했으니 지금 고칠 근거는 없다.
- Delegation is a starting scope가 한 문단에 여섯 가지(위임의 선, 자기 구성의 선, 관찰된 경향, 누구 이름으로 행동하는가, Rules와 상시 허락, 교정이 가는 곳)를 싣는다. 나누면 설계가 나아진다는 증거는 없다.
- 도구에 대한 판단은 스크립트·precheck 문단 하나이고 제한의 형태다. 봇의 전문성이 홈이 아니라 스킬에 사는 경우(투천의 invest)는 표의 마지막 줄에 사실로만 있다.
- 길이를 다루는 이름 붙은 판단이 없다. bot-maker로 만든 SOUL은 여전히 길다(README 기준 약 8KB 대 5KB).

### 그대로 두는 앞선 결정 (새 증거 없이는 다시 열지 않는다)

혼자 완결, SKILL.md 한 파일, 다른 스킬 이름을 쓰지 않음, 모든 SOUL에 같은 문단을 처방하지 않음, Orca 사실은 줄마다 출처. 출처: `.claude/plans/261206_bot-maker 스킬 계획.md` 「합의된 결정」, `CONTRIBUTING.md`.

## 스킬의 구조 (변경 없음)

- **SKILL.md 섹션:** 도입, What a bot is made of, What earns a place in a bot(여덟 판단), Working with the owner, Reading Orca as it is now, When the design is done. 이번에 한 글자도 바꾸지 않는다.
- **디렉터리 트리:** `.claude/skills/bot-maker/SKILL.md` 하나다. `references/`, `data/`, `scripts/`가 없다.
- **코드가 없는 이유 (Model over machinery):** 이 스킬이 주는 것은 설계 판단이고, Orca를 읽는 일(`--help`, `orca skills get`, 대화 기록 grep)은 모델이 자기 도구로 한다. 모델의 도구로 닿지 않는 곳도, 매번 똑같이 가는 기계적인 일도 없다. CLI 명령 표면은 없다.
- **새로 넣는 판단:** 없다. 보류한 후보의 속성과 근거는 위 표에 있다.

## 구현

파일을 바꾸는 단계가 둘이라 트래커는 열지 않는다. 브랜치는 `main`에서 판다.

### 1. README.md 5절의 "What this does and does not show"

`README.md`는 영어다. 두 군데를 고친다. 아래 영어 문장은 기록과 대조해 범위를 좁힌 것이니 그대로 쓴다.

(a) 둘째 항목(78행)의 마지막 문장을 바꾼다.

- 지금: `The current text has not been through the same blind reading.`
- 바꿈: `The current text has not been through the same blind reading; its owner read all of it in a Korean rendering on 2026-12-08 and approved it unchanged.`

(b) 마지막 항목(80행) `- Nothing here watched a real bot run for days, a bot open the skill to rework itself, or Orca's nightly tidy-up acting on a home.` 한 줄을 지우고, 그 자리에 아래 세 항목을 넣는다.

```markdown
- One bot designed with the skill has been through its first night of scheduled runs, with its owner answering items for part of it. After a scheduled run failed it added no schedule: a later run found the failure in the bot's own records and changed one sentence of an automation file, as its `SOUL.md` lets it, then two minutes later took back the cause that first edit had asserted. The two merges it made with nobody asking were the two cases its `SOUL.md` names. It made the edit without opening the skill, which was listed in front of it.
- That scheduled run ended at its start on a usage-limit message; the same message, with the same reset time, had appeared about twenty minutes earlier in one of the owner's own Claude Code sessions. The run's chat held no reply from the bot, the saved run history shows no second attempt, and a later run found and reported the failure about six hours on. What the Orca app showed the owner was not checked. The skill says nothing of this yet: it is one night, and a line waits on more.
- This looked at one nightly tidy-up that added a note. Nothing here watched a bot over several days, or how its notes change over several nights.
```

문장마다의 근거(위 「첫 밤 관찰」에 시각과 기록이 있다):

| 문장 | 근거 |
|---|---|
| first night of scheduled runs, owner answering items for part of it | 장전·장중·장후의 첫 실행. 성진이 22:53 KST 무렵 항목 7·8·9에 답함 |
| added no schedule | 자동화는 설계 때의 셋 그대로 |
| a later run found the failure in the bot's own records | 장후 `4b243617…` 21:32:37Z |
| changed one sentence … as its `SOUL.md` lets it | 홈 커밋 `a3d6531`. 투천 SOUL "내 설정은 내가 정한다" |
| two minutes later took back the cause | `4501ac3`, 2분 23초 뒤 |
| two merges … two cases its `SOUL.md` names | #16, #17. 투천 SOUL "머지도 둘은 내가 한다". Home Chat의 #21은 성진과의 대화 중이라 여기에 넣지 않았다 |
| without opening the skill, which was listed | Skill 호출 bot-maker 0회, 스킬 목록에 표시 |
| ended at its start on a usage-limit message | `16a0f088…` 15:30:03Z, `dispatch_failed` |
| same message, same reset time, about twenty minutes earlier | `58119189…` 15:10:28Z |
| chat held no reply; no second attempt | `orca bot chats`에 last said 없음. 실행 이력에 장중 한 건 |
| about six hours on | 15:30:03Z → 21:32:37Z(발견), 21:39:10Z(요약) |
| one nightly tidy-up that added a note | `2f242bf2…` 12-07T18:00Z |

README의 다른 곳(Project Status의 "The next evidence that matters is real use." 등)은 그대로 둔다. 여전히 맞다.

### 2. 이 계획 파일

계획이 승인되면 훅(`~/.claude/hooks/rename_plan_file.py`)이 이 파일을 `.claude/plans/` 안에서 `<승인일 YYMMDD>_bot-maker v0.1 점검과 첫 밤 관찰.md`로 바꾼다(같은 이름이 있으면 `-2`가 붙는다). 구현 세션은 `git status --short .claude/plans`로 미추적 `.md` 하나를 찾는다. 그것이 이 계획이다. 이름이 여전히 `users-seongjin-coding-bot-mak-…`로 시작하면 훅이 바꾸지 못한 것이니 `261208_bot-maker v0.1 점검과 첫 밤 관찰.md`로 직접 바꾼다. 그 파일을 README 변경과 같은 PR에 넣는다(앞선 두 계획도 `.claude/plans/`에 커밋돼 있다).

### 커밋과 PR

- 커밋 하나, PR 하나다(이유 하나: v0.1 점검의 결과를 남긴다). 제목: `docs: v0.1 점검 결과와 첫 밤 관찰을 README에 적는다`.
- PR 본문은 템플릿이 없으니 `## 무엇을 바꿨나` / `## 왜` / `## 검증` 순서로 쓴다. `## 왜`에는 본문을 고치지 않은 이유(전문 승인, 한도 사실은 하룻밤이라 보류)와 다시 열 조건을 적고, 세부는 이 계획 파일을 가리킨다.
- 커밋 본문에는 결정과 버린 대안을 적는다: 한도 사실을 지금 본문에 넣는 안(성진이 보류), 전역 CLAUDE.md에 bot-maker를 여는 항목을 더하는 안과 설명문에서 봇 쪽을 빼는 안(성진이 홈이 받치는 쪽을 고름).
- `gh pr merge --squash`로 머지한다.

## 검증

| 무엇 | 명령 | 통과 기준 |
|---|---|---|
| SKILL.md를 건드리지 않았다 | `git diff --stat main -- .claude/skills` | 출력 없음 |
| 플러그인 검증 명령이 통과한다 | `claude plugin validate --strict .claude/skills` | exit 0. 약한 증거다(앞선 계획의 「구현 기록」: frontmatter를 깨뜨린 사본도 통과했다) |
| README가 계획의 글과 같다 | `git diff main -- README.md` | 바뀐 것이 78행의 한 문장 교체, 80행 한 줄 삭제, 새 항목 세 줄 추가뿐이고, 새 글이 위 (a)·(b)와 글자 그대로 같다 |
| 계획 파일이 PR에 들어갔다 | `git diff --stat main -- .claude/plans` | 새 파일 하나(`…_bot-maker v0.1 점검과 첫 밤 관찰.md`) |

skill-maker 「When the skill is done」과의 대조:
- 전문 승인: 2026-12-08에 성진이 한국어 읽기용 판으로 전문을 읽고 걸리는 곳이 없다고 했다. 번역을 거친 승인이라는 한계는 장부에 적었다.
- 다른 모델 계열의 검토: 본문이 바뀌지 않아 본문 검토는 새로 돌리지 않는다. v0.1 본문은 Claude·GPT·Gemini 검토를 거쳤다(`contrast/audit/reviews/`). 이 계획은 아래 「독립 검토」를 거쳤다.
- 코드: 없다.
- 개발 기록: 이 계획 파일과 PR 본문에 둔다.

**어느 검사도 보여 주지 못하는 것.** 전문 승인은 본문이 여러 실제 세션에서 어떻게 작동하는지의 증거가 아니다. 지금 본문으로 만든 설계는 여전히 블라인드로 읽히지 않았다. 실사용은 한 봇의 하룻밤이고, 그 밤도 일부는 성진이 깨어 있었다.

## 독립 검토 (GPT, 2026-12-08)

`delegate` GPT 작업자(`gpt-6.2-sol` medium, 읽기 전용, run `20261208-195725-plan-review-de95`)가 초안을 기록과 대조해 검토했다. 다른 모델 계열의 검토는 이 하나다.

- **반영:**
  - README 문장의 범위를 좁혔다. "무인으로 하룻밤"을 "예약 실행의 첫 밤, 일부는 소유자가 항목에 답함"으로, "무인 머지가 선 안"을 "요청 없이 한 머지 둘이 SOUL이 적은 두 경우"로, "채팅에 아무것도 닿지 않았다"를 "그 실행의 채팅에 봇의 답이 없었다, 앱이 무엇을 보였는지는 확인하지 않았다"로 바꿨다.
  - "봇은 소유자와 한도를 함께 쓴다"는 일반론을 이 설치에서 본 것(같은 문구와 리셋 시각)으로 바꿨다.
  - "원인부터 봤다"를 "실패를 찾아 고쳤고, 첫 수정의 단정을 바로잡았다"로 바꿨다.
  - 밤 정리 문장의 범위(한 건)를 적었다.
  - 훅이 이름을 바꾸지 못했을 때의 처리, README 검증 기준, 문장별 근거 표를 넣었다.
  - `postclose.md`가 `intraday.md` 대조를 말하지 않는다는 서술을 바로잡았다(대조는 말하고, 없을 때의 처신이 없다).
  - 건너뜀과 `dispatch_failed`가 다른 종류라는 것, `plan.md`가 낡은 일에 대해 Live over copied가 말하지 않는 부분, 밤 정리가 바깥 원본의 사본을 만든 첫 사례라는 것을 관찰에 적었다.
  - 관찰한 실행 기록이 `CONTRIBUTING.md`의 출처 목록에 없다는 것을 보류 후보에 적었다.
- **검토가 확인하고 문제없다고 한 것:** README의 "지금" 인용이 글자 그대로 맞는다. (a)의 전문 승인 서술이 이 대화의 답과 맞는다. Skill 호출 수와 홈 커밋의 순서가 맞는다. PR 템플릿이 없다.
- **검토가 하지 못한 것:** `orca automations runs`는 샌드박스에서 실패해, 실행 이력은 이 대화에 남은 출력으로 대조했다.

## 이 계획 밖이지만 알릴 것 (투천 쪽, 성진에게 전했다)

- Home Chat에서 봇이 AAOI PR #21(`c3be4d4`)을 요청 없이 직접 머지했다(12-07T14:00Z 무렵). 봇은 "판단 변화가 아니라 이미 하신 매매"라고 읽었지만, 보유 판단과 매도 관문을 다시 쓴 PR이라 SOUL이 성진 몫으로 둔 종류에 가깝다. 위임 안이었는지는 성진이 정할 일이다.
- `runs/<세션>/plan.md`는 성진이 항목에 답해 머지가 일어나도 고쳐지지 않는다. `automations/reanalysis.md`에 `runs/`를 고치라는 말이 없다.
- 시작하지 못한 실행의 독자가 다음 장전(예정상 22시간 뒤)뿐이다. `postclose.md`에는 `intraday.md`가 없을 때 무엇을 볼지가 없다.
- MEMORY.md에 "AAOI는 보유 종목이 아니다"가 들어갔다. 다시 사면 낡은 줄이 된다(`orca bot memory forget`으로 지운다).
