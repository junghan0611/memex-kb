# NEXT — memex-kb

지금 다음 한 걸음만 적는다. 닫힌 일은 `CHANGELOG.md`, 운영 지식은 각 스킬과 README 가 정본이다.

# RAIL — 현재 좌표

- [x] MinerU 4.5.6 로컬 전환, gpu2i·Upstage 정리, *The Infinity Machine* 완독
- [ ] **다음 책 선정 (GLG)** ← **CURRENT**

# NOW

- **Current**: *The Information*(Gleick) 번역 진행 중(2026-01-02). 프롤로그 파일럿 완료: 번역 4청크 + 각주 20개, 읽기용 EPUB과 공부용 Org을 `~/sync/man/books/information/`에 둠. GLG 청취 피드백 대기. 책 헌장과 결정 사항은 같은 폴더의 `CANONICAL.md`에 있다. 작업 폴더는 `~/repos/3rd/translate-book/tests/.artifacts/information-full/`이다. 각주 연결·주입과 Org 수확은 `./run.sh booktrans-bridge`로 하고, 책마다 다른 점은 booktrans 스킬의 “Linked footnotes and the Org harvest”에 적는다.
- **Next — 스캔책이면**: 첫 20쪽만 `./run.sh mineru-parse <PDF> <OUT> --pages 1-20` 으로 돌려 4.5.6 출력과
  속도를 확인한 뒤 나머지를 tmux 로 돌린다. 책 한 권 전체를 4.5.6 으로 돌린 적은 아직 없다.
- **Next — 번역서면**: booktrans 스킬의 "Chapter batches" 레시피로 바로 들어간다.
- **Read**: `.claude/skills/scanbook/SKILL.md` 또는 `.claude/skills/booktrans/SKILL.md`
- **Do not touch**: 끝난 책의 재파싱(교정 config 가 3.2.1 출력 기준), 번역·스캔 본문의 공개 커밋,
  upstream `translate-book` 수정.

# 날짜가 있는 일

- **2027-02-20** Threads 토큰 갱신: `./run.sh threads-token-refresh` (만료 2027-02-27, 캘린더 등록됨).
  갱신한 날 다음 일정도 등록한다.

# LEDGER — 급하지 않은 것

- [ ] 변환 회귀 검사를 명령 하나로: 책 5권의 `mineru2org.py` 출력이 바뀌지 않았는지 확인
- [ ] Threads 토큰 자동 갱신 + 실패 시 `dm`
- [ ] 로컬 파싱이 너무 느리면 유료 API 검토 (후순위, 제공자 미정)
- [ ] 물리의정석 3차: 서문 추가, 전수 읽기. 인공지능시대: 미상 글자 4곳(`.candidates.log`)
- [ ] paper2org: `jacobian-lens` 소비자 인계, DOCX export. `paper2org-interactive` 자동 검증과
      캡슐 `serveAndVerify` path guard 강화. jspace 외 논문이 통과하기 전에는 범용이라 주장하지 않는다.

# PAUSED — GLG 가 다시 열 때만

- *The Tao of Physics* 번역: 114 chunk 중 3개 완료. 정본 `~/sync/family/books/capra/CANONICAL.md`
- ROSSE 배포(이슈 #4): 손 배포 중. 도구와 규칙은 `.claude/skills/syndicate/`
- 한글 textlint + kime: `textlint-ko/README.md`
