# NEXT — memex-kb

지금 다음 한 걸음만 적는다. 닫힌 일은 `CHANGELOG.md`, 운영 지식은 각 스킬과 README 가 정본이다.

# RAIL — 현재 좌표

- [x] MinerU 4.5.6 로컬 전환, gpu2i·Upstage 정리, *The Infinity Machine* 완독
- [x] **The Information 프롤로그~15장·에필로그 청취판 생성**
- [ ] **GLG 청취 피드백 및 용어 교체 인덱스 논의** ← **CURRENT**

# NOW

- **Current**: *The Information*(Gleick) 프롤로그~15장·에필로그·감사의 글 청취판 `~/sync/man/books/information/information-ko-listening-cover.epub`, 학습용 `Gleick_2012_The_Information-ko-clean-quotes.org` (빈 인용 표식 190개 제거·원본 표지 포함; 이전 판 보존). EPUBCheck 0오류·0경고, EPUB/Org 각주 참조·정의 784쌍, 이미지 64파일, Org 이미지 링크 303개 모두 존재. GLG의 기기 표본 확인은 통과했으며 전체 문장 대조와 전편 청취는 미완료. 참고문헌·색인 등 원서 뒷부분은 이 판에 포함하지 않음.
- **Next**: GLG 기기 청취 피드백을 받고 용어 인덱스·안전한 일괄 교체를 논의한다. 12장 수식 일부는 원본 EPUB에서도 위첨자가 빠져 보여 다른 원전 대조 전 수정하지 않는다. 책 헌장 `~/sync/man/books/information/CANONICAL.md`는 프롤로그 당시 기록이라 일부 낡았음. 작업 상태는 `~/repos/3rd/translate-book/tests/.artifacts/information-full/Gleick_2012_The_Information-en_temp/`에 보존.
- **주의**: 15장의 위첨자 없는 ♦ 한 건은 원본 EPUB `dummy_split_042.html#filepos1375700`을 대조해 수동 연결. `booktrans_bridge.py`의 기호 선택·override·미해결 기호 처리에 회귀 검사를 추가했지만 EPUB마다 구조와 매칭 근거를 확인해야 한다. 표지·빈 인용 표식 제거는 booktrans 스킬의 검토 패턴이며 자동 후처리 기능은 아니다.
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
