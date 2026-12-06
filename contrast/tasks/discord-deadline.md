# 과제

디스코드에서 내가 들어가 있는 서버 몇 곳의 대화를 매일 다 따라가기가 어려워. Orca 봇을 하나 만들어서, 내가 놓치면 안 되는 논의를 알아서 챙겨 주게 하고 싶어. 이 봇을 설계해 줘.

## 성진의 환경 (사실)

- 이 맥에는 `discord` 스킬이 있다(`~/.claude/skills/discord`, 모든 Claude Code 세션과 봇에 보인다). 설명: "Read Discord as the user, read-only, through their own token: list servers, channels, threads and DMs, read a channel's or thread's messages into a local SQLite archive and a transcript, use Discord's own search, show what the archive already holds without a request, download and view the files and images attached to messages, and query the archive with SQL. … Not for sending, reacting or any change on Discord."
- Orca 봇은 이 맥에서 돈다. 성진은 한국에 있다.
- 이 서버들에서는 며칠 뒤 마감인 투표나 신청 공지가 가끔 올라온다. 하루 한 번 브리핑이면 충분한 날이 대부분이다.
