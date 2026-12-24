# contrast: 봇 설계 비교 실행

bot-maker(`.claude/skills/bot-maker/SKILL.md`)가 봇 설계를 낫게 하는지 보는 유지보수용 장치다. 스킬을 쓰는 모델은 이 폴더를 읽지 않는다. 격리된 headless Claude에게 같은 과제를 조건만 바꿔 주고, 나온 설계를 조건을 가린 채 채점한다.

## 무엇이 어디에 있나

- `run.sh`: 칸을 돌린다. 사용법, 조건, 종료 코드는 파일 머리의 주석에 있다.
- `tasks/`: 과제 문장. `common.md`는 모든 과제 뒤에 붙는 꼬리다. `held-out*.md`는 회차마다 새로 받은 숨긴 과제로, 이미 본 것이라 다음 회차에는 다시 쓰지 않는다(새 과제를 받을 때 겹치지 않게 하려고 남겨 둔다).
- `evolve.py`, `blind_evolve.py`, `evolve/`: 교정받은 봇 장면. 이미 있는 집에 소유자의 교정(`evolve/corrections-*.md`)을 차례로 넣는다. `evolve/how-i-change.md`는 1회차에서 SOUL.md에 붙여 시험한 문단이고, 본문에는 처방하지 않기로 했다.
- `frame/skill-maker.md`: K 조건의 본문. `~/.claude/skills/skill-maker/SKILL.md`에서 frontmatter를 뺀 것이다.
- `vendor/`: 칸마다 `inputs/orca/`로 들어가는 Orca 문서(명령 help, Orca 가이드, 봇 대화 앞에 붙는 글).
- `vendor-LICENSE`: `vendor/`의 문서에 적용되는 Orca의 MIT 라이선스 고지. `run.sh`와 `blind.py`가 `vendor/`를 통째로 복사하므로, 비교 입력에 섞이지 않게 폴더 밖에 둔다.
- `audit/r1-gpt.json`: 1회차(r1)의 채점 기록. r1의 입력(번들의 틀에서 뽑은 Orca 문서, F·S 조건의 사실 문서)은 더는 쓰지 않아 뺐다.
- `facts/orca-facts.md`: 채점자와 검토자에게 주는 확인된 Orca 사실. 출처는 줄마다 달려 있다.
- `blind.py`: 한 label(쉼표로 여럿)의 칸을 레포 밖 폴더에 별칭(`x1`…)으로 복사한다. 조건을 드러내는 낱말(`audit/mask-terms.txt`)은 복사본에서만 가린다. 별칭 대응표는 `runs/<label>.blindmap.tsv`에 남는다.
- `audit/prompt.md`, `audit/schema.json`: 채점 프롬프트와 답의 JSON 스키마. 채점자는 `blind.py`가 만든 폴더를 작업 폴더로 삼고, 그 안의 `GRADING.md`가 이 프롬프트다.
- `audit/domain-prompt.md`: 두 번째 채점 질문. 설계가 봇에게 주는 도메인 지식(전문가는 알고 모델은 틀리는 것)이 얼마나 되는지를 조건을 가린 채 견준다. 구조만 보는 `prompt.md`가 재지 못하는 것이라 따로 묻는다. 같은 폴더의 `DOMAIN.md`다.
- `audit/r2-*`, `audit/r3-*`, `audit/reviews/`: 2·3회차의 채점, 별칭 대응표, 세 모델 검토에서 나온 지적과 처리.
- `runs/`: 실행 산출물. 커밋하지 않는다.

## 입력을 뽑은 시점

- `vendor/`: 2026-12-06, 설치본 Orca 1.4.267.
- `frame/skill-maker.md`: Skill Maker 레포 커밋 `91bda6a`.
- 칸의 모델: `run.sh`의 `MODEL` 기본값 `claude-opus-5-5`.

비교는 같은 회차, 같은 입력으로 돌린 조건끼리만 한다. 회차가 다르면 Orca 문서와 본문이 달라져 있어 수치를 견줄 수 없다.

## vendor를 다시 뽑는 법

- help: `orca bot --help`와 `bot create|list|chats|connectors|tools add|item add|item set|item done|memory forget|look-around set|new-chat|work list|reply`의 `--help`, `orca automations create|edit|list|show|trigger-options|run|runs --help`. zsh 반복문에서는 여러 낱말 명령을 `${=c}`로 나눠야 한다.
- 가이드: `orca skills get orca-cli --reference bots`, `orca skills get orca-cli --reference automations`.
- 봇 대화 앞에 붙는 글: 봇의 대화 기록(`~/.claude/projects/` 아래 봇 집 경로의 세션 `.jsonl`)에서 `systemPrompt` 첨부 가운데 `Your home is the current folder.`가 든 조각을 꺼낸다. 봇 이름은 `<name>`으로 바꾸고 `## SOUL.md`와 `## MEMORY.md` 아래의 내용은 지운다(소유자의 사적인 내용이다). First run 글은 새 봇의 첫 대화 기록의 첫 user 메시지에 있다.
- 봇이 한 번도 돈 적이 없으면 번들의 틀에서 찾는다: `/Applications/Orca.app/Contents/Resources/orcad-template/orcad-server.js`, 앵커 `Your home is the current folder.`. 파일이 한 줄로 압축돼 있으니 `grep -o`에 앞뒤 글자 수를 제한해서 쓴다(`grep -o '.\{0,200\}Your home is the current folder\..\{0,4000\}'`). 번들에는 변수 자리가 남은 틀만 있어서 봇이 실제로 받는 글과 다르다.

## 눈가림이 지켜야 할 것

read-only 작업자도 디스크의 무엇이든 읽을 수 있다. 그래서 채점자와 블라인드로 읽는 사람에게는 `blind.py`가 레포 밖에 만든 폴더만 주고, 프롬프트에 레포 경로, `runs/`, 스킬 본문의 경로, 대응표를 적지 않는다. `prompt.md`와 `result.json`은 첫 줄과 본문이 조건을 드러내므로 복사하지 않는다.
