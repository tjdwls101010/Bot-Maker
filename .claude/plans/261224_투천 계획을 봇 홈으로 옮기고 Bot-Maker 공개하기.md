# 투천 계획을 봇 홈으로 옮기고 Bot-Maker 공개하기

## Context

성진은 Bot-Maker 레포의 `.claude/plans`에 있는 투천(Orca 봇) 구현 계획을 투천의 홈 `/Users/seongjin/.orca/bots/bot/.claude/plans`로 옮기고, 그 뒤 Bot-Maker(`tjdwls101010/Bot-Maker`, 지금 PRIVATE)를 public으로 돌리길 원한다. 계획은 그것이 설명하는 SOUL·자동화 옆에 있어야 투천의 이력에서 바로 닿고, Bot-Maker에는 스킬과 그 근거만 남는다. 봇 홈은 별도 git 레포 `tjdwls101010/Nonstop-Invest`(PRIVATE, 옛 이름 Bot-Of-Invest)다.

## 결정 (성진, 2026-12-24)

| 결정 | 버린 대안과 알고 고른 점 |
|---|---|
| 지금 레포를 그대로 public으로 바꾼다 | 이력을 비운 새 레포를 만들어 공개하기(내 추천). 성진은 옮긴 뒤에도 계획 두 개의 전문이 git 이력과 PR #4·#6에 공개된다는 설명을 듣고 이쪽을 골랐다. 이력을 다시 쓰지 않는다 |
| 옮기는 것은 `261206_투천 봇을 bot-maker 틀로 다시 설계.md`와 `261208_투천에게 모의계좌를 맡기기.md` 둘이다 | `261208_bot-maker v0.1 점검과 첫 밤 관찰.md`는 bot-maker의 기록이라 **고치지 않고** 남긴다. AAOI 매도와 재분석 종목 이름이 공개된다는 설명을 듣고 정했다 |
| 앞으로의 봇 계획을 어디에 둘지 규칙은 적지 않는다 | CONTRIBUTING.md에 한 줄 넣기(내 추천) |
| Orca의 MIT 고지를 넣는다 | `contrast/vendor/`를 빼기. 이 폴더는 Orca 문서 사본이라 공개 배포에는 고지가 따라야 한다 |

고지 파일의 자리는 질문 때 말한 `contrast/vendor/LICENSE`가 아니라 `contrast/vendor-LICENSE`로 한다. `contrast/run.sh:39`가 `vendor/*`를 비교 실행의 입력으로 통째로 복사하고 `contrast/blind.py:75`도 폴더째 복사해서, 안에 두면 비교 조건의 입력이 바뀐다.

## 확인한 사실

- 두 계획을 이름으로 가리키는 곳은 두 계획 자신뿐이다(`~/Coding`, `~/.orca/bots`, 스킬, 훅, Invest 볼트의 md·py·sh·json 검색). 고칠 링크가 없다. 계획 본문의 경로는 당시 기록이라 고치지 않는다.
- 봇 홈의 `.claude/plans`는 빈 폴더로 이미 있고 `.gitignore`에 걸리지 않는다. 로컬 main과 `origin/main`은 같다(0/0). 작업 트리에는 봇의 미커밋 변경(`MEMORY.md`, `runs/`, `memory/` 등)이 있다: 건드리지 않는다.
- 공개 전 점검: PR 참조까지 포함한 전체 이력(블롭 86개와 커밋 메시지)에서 토큰 꼴, 키 대입문, 전화번호, 계좌번호 꼴이 0건이다. 커밋 작성자 이메일은 이미 성진의 프로필과 다른 공개 레포에 있다.
- Orca 라이선스는 설치본 태그 `v1.4.267`과 main의 `LICENSE`가 같은 파일이다(1070바이트, blob `fbf46fc1`).

## 단계

구현을 시작할 때 `TaskCreate`로 아래 네 단계를 트래커에 올린다. 커밋·PR은 전역 CLAUDE.md의 형식을 따른다. 순서는 지킨다: 홈에 들어간 것을 확인한 뒤에 원본을 지우고, 공개는 맨 마지막이다.

1. **봇 홈에 더하기.** 투천의 실행이 같은 홈 체크아웃에서 도니 그곳에서 브랜치를 바꾸지 않는다. 스크래치패드에 `origin/main`에서 판 워크트리(`docs/plans-from-bot-maker`)를 만들어 두 파일을 같은 이름으로 `.claude/plans/`에 복사하고, PR을 스쿼시 머지한다. 커밋 본문에 원래 이력의 자리를 적는다: Bot-Maker `f3013b5`(#4), `20a7bd7`(#6). 머지 뒤 홈에서 `git pull --ff-only`를 하고 워크트리를 지운다. ff가 안 되면 도는 실행이 커밋을 만든 것이니 강제로 맞추지 말고, 그 커밋이 푸시된 뒤 다시 한다.
   - 완료 판정: 홈의 두 파일 sha256이 `0df69615…4ecbc7`, `7a88b77a…df4a50`(원본과 같음)이고, 홈의 기존 미커밋 변경이 그대로다.
2. **Bot-Maker에서 빼기.** main에서 판 브랜치에서 두 파일을 `git rm`하고, 이 계획 파일을 같은 PR에 넣는다. PR 본문에 옮겨 간 곳과, 전문이 이력에 남는 것을 성진이 알고 정했다는 사실을 적는다.
   - 완료 판정: `git ls-files .claude/plans`에 `261206_bot-maker 스킬 계획.md`, `261208_bot-maker v0.1 점검과 첫 밤 관찰.md`, 이 계획만 있다.
3. **Orca 고지 넣기.** 별도 PR. `gh api "repos/stablyai/orca/contents/LICENSE?ref=v1.4.267"`의 내용을 `contrast/vendor-LICENSE`로 저장하고, `contrast/README.md`의 「무엇이 어디에 있나」 `vendor/` 줄 아래에 이 파일이 무엇이고 왜 폴더 밖에 있는지 한 줄을 더한다.
   - 완료 판정: `git hash-object contrast/vendor-LICENSE`가 `fbf46fc17dacb1f65e03e2b6290eb53ba94b149d`이고, `contrast/vendor/`는 바뀌지 않았다.
4. **공개.** `gh repo edit tjdwls101010/Bot-Maker --visibility public --accept-visibility-change-consequences`.
   - 완료 판정: 로그인하지 않은 `curl`로 `https://github.com/tjdwls101010/Bot-Maker`와 `https://raw.githubusercontent.com/tjdwls101010/Bot-Maker/main/README.md`가 200이다. `gh repo view tjdwls101010/Nonstop-Invest --json visibility`는 여전히 PRIVATE다.

## 검증

각 단계의 완료 판정을 실행하고 결과를 PR 본문과 보고에 적는다. `bash -n contrast/run.sh`가 통과하고 `~/.claude/skills/bot-maker` 심링크가 여전히 `SKILL.md`를 연다. 비교 실행은 돌리지 않는다: 스킬 본문과 `vendor/`가 바뀌지 않는다.
