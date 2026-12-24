# NEXT — memex-kb

휘발성 후속 작업 메모. 영속 사실은 AGENTS.md / docs / 커밋 / `.claude/skills/scanbook/SKILL.md` /
per-book `mineru/README.md` 로 옮긴다. 이 파일은 "지금 다음 한 걸음"만 가볍게 유지한다.

> scanbook 작업은 항상 **scanbook 스킬 먼저 읽기**. 원격 gpu2i 서버·교정전략·봉합판단·함정이 거기 있다.

---

# RAIL — 현재 좌표

- [x] **장 단위 배정으로 1–5장 검토용 EPUB 생성** — 목차·각주·EPUBCheck 통과
- [x] **1–5장 청취 피드백 수령(긍정) + 6–10장 소넷 dispatch** — 2026-12-24, `claude -p` 워커 5개 병렬
- [x] **1–10장 청취판 EPUB 전달** — EPUBCheck 0경고, 목차 10개, 각주 312쌍, sha256 `4e90d340…`
- [x] **11–20장+에필로그+감사의 글 소넷 dispatch** — 100청크 2웨이브(6+5), 7분 소요
- [x] **본문 전체 EPUB 전달** — `~/sync/man/shares/infinity-machine-ko-full.epub` 454K, EPUBCheck 0, TOC 22항목, 각주 633쌍, sha256 `d364f649…`
- [x] **GLG 최종 스코프 결정 수령** — 서론 포함·1–5 통일 승인·merge_and_build 시험·워터마크 제거·기계학습 유지
- [x] **서론(chunk0003–0006, `# 들어가며`) 소넷 번역·기록** — 각주 [^1]–[^6] 포함 무결
- [x] **워터마크 23곳 제거 + 1–5 통일 4곳 적용** — 재기록 24+4청크 (14:14판 full.epub은 스테일 되어 shares에서 제거)
- [x] **merge_and_build 전책 빌드 시험 PASS** — 234파일 merge → docx/epub/pdf 전 OK(Calibre book.epub EPUBCheck 0). 미번역 구간은 preserve_sections 시맨텍 원문 복사(0001–0002, 0183–0234, run_state 미기록 — 번역 아님)
- [x] **최종 청취판 전달** — `~/sync/man/shares/infinity-machine-ko-final.epub` 464K, EPUBCheck 0, TOC 23항목, 각주 619쌍, 워터마크 0, sha256 `32c9940b…`
- [x] **용어집 공개 커밋** — `290c18b` `docs/vocabularies/infinity-machine-ko.json` 67용어 (로컬, 푸시 대기)
- [ ] **booktrans 스킬 개선 패치 — GLG 승인 대기** ← **CURRENT**
- [ ] **푸시·최종 제목 확정** ← **PAUSED: GLG 결정 대기**

# NOW — booktrans 청취판

- **Current**: 완역 마무리. 청취판=`infinity-machine-ko-final.epub`(pandoc, 서론 포함, 워터마크 0, sha `32c9940b`). 정식 전책 부산물=아티팩트 폴더 book.epub/docx/pdf(Calibre). 제목은 시행 “The Infinity Machine — 무한 기계”(title.txt) — 최종 한국어 제목 미정. 1–5장 실 필자는 코디(pi-durable) subagent gpt-6.2-sol, 6장·서론부터 전부 소넷 `claude -p`.
- **Next**: ① 스킬 개선 패치 6건 반영 승인(claude -p 레시피·플래너 각주 노이즈 판별법·이름 사전검색 규칙·용어 띄어쓰기 정준·웨이브 시점 참조·빌드 전 통일 패스) ② glossary 커밋 푸시 여부 ③ 최종 제목 확정 ④ `vocabulary_handoff.json` dictcli/andenken 인계.
- **Read**: [booktrans skill](.claude/skills/booktrans/SKILL.md); 이번 세션 worker_ch06–20·tail.log, verify 스크립트, `vocabulary_handoff.json`.
- **Do not touch**: 1–5장 기청취 본문의 무허가 재번역, 공개 릴리즈에 책/번역 첨부, upstream 수정·fork.

## PAUSED — earlier calibration checkpoint

upstream-first 경계, *The Tao of Physics* 전처리·Sonnet 1-chunk calibration,
book charter·core glossary·OMP quality calibration은 `v2026.9.20` CHANGELOG로
이관했다. 현재 좌표: Tao calibration 3/114 완료 → own pipeline이 Luna
비교선보다 나은지 판정 → 더 중요한 책을 위해 의도적으로 중단.

# NOW — booktrans: *The Tao of Physics*

- **Stem**: GLG가 직접 듣고 읽을 수 있는 한국어 EPUB. scanbook 엔진 판정은 아래 RETURN 좌표에 보존.
- **Artifact**: `/home/junghan/repos/3rd/translate-book/tests/.artifacts/The_Tao_of_Physics_Fritjof_Capra_temp/`
  (114 chunks; `chunk0004`·`chunk0001`·`chunk0002` 완료·tracked·meta consumed). 원본·final delivery·Luna 비교선·표제/병기 정책은
  `/home/junghan/sync/family/books/capra/CANONICAL.md`가 정본이다.
- **Current**: quality calibration은 여기서 닫는다. `chunk0001`·`0002`·`0004`의 source/output/meta/run-state는 다음 책의 OMP 검수 기준으로 보존한다.
- **Resume only if GLG decides**: fresh OMP worker 하나로 `chunk0003`을 열거나, 1장을 끝내 EPUB/TTS 실청취한다. throughput을 관성으로 재개하지 않는다.
  Entwurf로 이 책의 번역자를 다시 열지 말 것 — 종료/정리 스위치가 없는 rail이다.
- **Display policy**: 한 번의 assigned chunk 안에서 의미 있는 기술·철학 용어는 첫 등장만 `한국어(source form)`, 이후는 한국어만.
  glossary target은 한국어만; parenthetical은 worker prompt의 표시 정책이다. 사람 이름·일상 산문은 무차별 병기 금지.
- **Luna baseline**: `/home/junghan/sync/family/books/capra/물리학의도_ko_gpt56_luna.epub`.
  문체·용어 비교 기준일 뿐 산출물을 섞지 않는다. Luna metadata는 Author Unknown/language eng이라 최종 own EPUB의 기준이 아니다.
- **Barrier**: worker output → PM 구조·의미·용어·display 검수 → `run_state record` → `prepare-merge` → 근거 기반 결정 → `apply-merge`.
  merge/검수 전 다음 worker 금지. 매 실측 뒤 GLG와 다음 배정을 결정하며, context usage가 300k 미만으로 관측되지 않으면 fresh worker만 연다.
- **Verify**: source/output nonempty, 문단·Markdown/image path/footnote·순서 보존, output/meta schema, `run_state status`, `merge_meta status`.
- **Read on resume**: `/home/junghan/sync/family/books/capra/CANONICAL.md` → `PHILOSOPHY.md` 두 번째 기둥 → `.claude/skills/booktrans/SKILL.md` → `~/repos/3rd/translate-book/SKILL.md`.
- **Do not touch**: upstream 수정/fork·`git clean -xdf`·병렬 선개시·번역 본문 PUBLIC commit. 기존 `output_chunk*.md`가 있어도 record 없이 완료로 보지 말 것.

## RETURN — scanbook 엔진 판정

- **Stem**: scanbook 엔진 판정 — Upstage 를 채택할지(이슈 #5). 단 2026-07-30 에 드러났듯
  **엔진보다 계측기가 먼저**였다.
- **Current**: 계측기 수정 완료. `diff_review` 정규화 비대칭 4종 제거(충돌 3,125→1,430,
  따옴표 잡음 1,464→0) + `cer_eval.py` 신설(`./run.sh cer-eval`). 이제 정량 CER 이 나온다.
  단 **vision-gold 기준**이지 adjudicated 아니다.
- **Next**: (1) 충돌 1,430개 중 **큰 블록부터** 페이지 이미지로 판정 → gold 오류도 함께 고쳐
  **adjudicated micro-gold** 고정 → (2) 같은 축으로 재측정 → (3) #5 채택 판정.
- **Blocker**: 없음. gpu2i MinerU(tmux `mineru` :30000) 가동, 로컬 클라 복구됨.
  단 **GPU 16GB 배타** — 다른 모델을 쓰려면 `vllm-api` 스왑이고 sudo 는 사람 손이다.
- **Read**: `.claude/skills/scanbook/SKILL.md` → 이슈 #5 → 봇로그 `20260606T130306`
  (오늘 서사·판단 근거는 거기 있다. 여기 다시 적지 말 것.)
- **Do not touch**: 도식 실린 문서를 `chart_recognition` 켠 채로 재지 말 것(환각). API 키 출력 금지.
  저작권 원문·raw 대량 산출물은 private `scanpdf/` 밖으로 내보내지 말 것. Opus vision 전사 복귀 금지.
  푸시는 **GLG 가 그 세션에서 명시 요청할 때만**.

---

## 후속 — Anthropic Distill paper2org

Closed work moved to `CHANGELOG.md` for `v2026.7.7`:

- `paper2org`: Anthropic Distill HTML → reproducible Org capture.
- `paper2org-html`: Org → Pandoc citeproc HTML with MathJax and rendered bibliography.
- `paper2org-pdf`: Org → acmart PDF via Emacs/TeX Live.
- Repo-local skill: `.claude/skills/anthropic-paper2org/SKILL.md`.

Open follow-ups:

1. [ ] `~/repos/gh/jacobian-lens/AGENTS.md` consumer handoff — keep conversion logic in memex-kb, write paper artifacts under `papers/anthropic/jspace/` in the consumer repo.
2. [ ] Optional DOCX export: evaluate Pandoc Org → DOCX or the existing Google Docs import path.
3. [ ] Optional TeX Live slimming: replace `scheme-full` with a curated acmart dependency set only if the dependency chase stays small.
4. [ ] Optional remaining `??` review: current unresolved refs point to figures absent from the captured source; leave as-is unless a concrete source target is found.

---

## 후속 — 인터랙티브 캡슐 (paper2org-capsule / -interactive)

CMD1·CMD2·CMD3 전부 완료 → `CHANGELOG.md` `v2026.7.28` 로 이관. 명제
**"org=SSOT, LaTeX/Typst 없이 인터랙티브 문서 생성"** PROVEN (jspace 84 figure 오프라인 hydrate).
운영 SSOT = `.claude/skills/anthropic-paper2org/SKILL.md`.

용어 고정: **캡슐 = resource bundle**(SSOT 아님). **SSOT = `interactive.org` + `capsule-manifest.json`**
(구조/배치=org, 런타임 바이트/provenance=manifest).

남은 후속:

- [ ] `--serve-check` 식 자동 검증을 `paper2org-interactive` 에도 (figure/mount parity + 외부0 assert).
- [ ] (선택) fidelity: `<d-front-matter>`/`<d-title>`/`<d-bibliography>` 재현. 단 d-title=pandoc title,
  d-bibliography=citeproc references 와 중복 주의 → 현재 d-article+d-contents+reset 로 충분.
- [ ] (선택) 대표 위젯 click/hover smoke 2~3개 (전체 순회 아님). 현 보장 = "load+full-scroll".
- [ ] (선택) interactive HTML/Org 에서 `capsule-manifest.json` 참조(provenance 가시/기계판독).
- [ ] **일반화 금지선**: bundle 은 jspace 전용 — J-space 외 논문 green 전까지 "generic Distill
  interactive" 주장 금지. Quarto 평가도 그 이후(이 증명엔 불필요).
- [ ] PDF/acmart 는 caption+link fallback 유지 (raw DOM 넣지 말 것).

**CMD1 하드닝 (비블로커, GPT 코드리뷰)**
- [ ] `serveAndVerify` path guard `f.startsWith(root)` → `path.resolve` + `relative()` `..` 검사로 강화.
- [ ] `external_requests`에 `blob:` 별도 분류(현재 `data:`만 skip).
- [ ] `mirror()` plain fetch = public static 전제. 쿠키/세션/생성응답 필요 논문은 `failed_requests`로 잡힘(v1 OK).

---

## ⏸️ 작업축 — ROSSE 배포 파이프라인 (이슈 #4) — 손 배포 모드, 자동화 보류

> **현황 (2026-07-07): 손 배포 모드.** ROSSE는 지금 GLG가 각 면에 **손으로 직접** 원문을 남기고, **해설본(가든 canonical)은 org 담당자가 GLG 글을 받아 작성** 중. 완전 자동화는 번거롭고 잘될지도 불확실 → `syndicate` 도구/스킬은 **당장 안 돌린다**(v2026.6.15 구축분·스킬은 그대로 보존, 필요할 때 재개). 아래 실전 사이클·자동화 항목은 전부 **저우선 보류**.

POSSE 변형 **ROSSE**(Raw Outside, Syndicate via own Site, Everywhere). 링크드인/저널 등 바깥 면에 손가락으로 남긴 날것 원문 → org 에이전트가 가든(notes.junghanacs.com) **canonical 해설본(autholog, 원문 내장)** 으로 만듦 → memex-kb 도구+스킬로 여러 공개면에 syndicate, **모든 면이 가든 링크로 수렴**. 전략 SSOT = 가든 노트 `20250324T110312`(POSSE) / `20250328T090326`(링크드인 날것면). 완성되면 힣봇 군단 주입.

### 면별 출력 규칙 (3겹)
입력 = 가든 canonical org 1개(SSOT). 거기서 3종 포맷으로 분기 → 면별 퍼블리셔.

| 포맷 | 면 | 내용 |
|---|---|---|
| **원문형** | 링크드인·페이스북 (블로그 아님) | 원문 + 가든 링크. 딱 이대로 |
| **전문형** | 네이버블로그·티스토리 | 가든본 전체 포스팅(원문이 가든본에 내장). **인터넷 짜집기 글 절대 금지** |
| **요약형** | 스레드·트위터·블루스카이·인스타 | 한/영 요약 + 가든링크, **매체별 글자수 기준 준수** |

### 쓰기(syndicate) 경로 — 두 종족
- **API-clean (직접 발행)**:
  - **Threads** ⭐ — `threads_exporter.py` 읽기 연동 有 + 토큰 스코프에 **`threads_content_publish` 이미 보유**(`refresh_threads_token.py:210`). publish 2단계(미디어컨테이너→발행)만 추가하면 끝. **MVP 첫 수직슬라이스**.
  - **Bluesky** — AT Protocol 공개 API, 앱 패스워드. 깔끔.
  - **Facebook** — Graph API **Page** 발행(개인 프로필 발행은 Meta 차단). 토큰 작업 필요.
  - **Instagram** — Graph API, 비즈니스계정 + 이미지 필수.
  - **Twitter/X** — API 유료·제한(후순위).
- **브라우저 자동화 강제 (공식 쓰기 API 없음 → 우회가 유일경로)**:
  - **네이버 블로그** — `naver_blog_crawler.py` 읽기는 잘됨(`naver-saiculture` = 이기상 선생 블로그 org 산출물). 쓰기 공식 API 無 → `browser-tools` 스킬(CDP) / 클로드 크롬 확장.
  - **티스토리** — Open API 2024 폐쇄 → 브라우저 자동화뿐.

### 전략 전환 (2026-06-15)
완전 자동화(API 발행) 트랙 1차 보류. **개인 프로필 발행이라 페북/티스토리/네이버 모두 공식 쓰기 API가 막혔거나 없음.** → 1차 = **복붙용 면별 포맷 묶음 1파일** 생성. 사람 복붙 or 브라우저 클로드가 소비. 면별 퍼블리셔가 복붙/브라우저로 수렴 = **스킬도 면별 N개 아니라 `syndicate` 하나**.

> 구축 완료분(syndicate 스킬·생성기·포맷 3종·노트 실행 헤딩)은 v2026.6.15 CHANGELOG로 이관. 운영 SSOT = `.claude/skills/syndicate/`.

### 1차 사이클 실측 기록 (2026-06-15 완료 — 이후 손 배포로 전환)

**1차 사이클 대상 = 노트 `20251121T132839` (갷발자 — 발자와 취향의 자기표현).** 링크드인 휘갈김→가든 정리의 표본. autholog 노트가 다수라 한두 사이클 돌려 포맷 실측.
- 입력 매핑: `해설`=본문(발자/취향/pi-shell-acp/케빈켈리/세션 섹션), `원문`=`* 출근길 원문 보존` 블록, `garden_url`=https://notes.junghanacs.com/notes/20251121T132839
- ⚠️ **요약형(스레드·트위터·블루스카이)은 AI가 과하게 다듬지 말 것** — 이 노트 자체의 교훈("손구락으로 터치터치", 취향=완성도 필터 아님). 취향 보존이 본질.
- ⚠️ **전문형(네이버·티스토리)**: 원문에 `lnkd.in` 숏링크 이미 박힘 + 본문에 denote 내부링크 다수 → 가든 밖에선 안 풀림. 붙일 때 외부 URL로 풀거나 가든 링크로 수렴 처리.
- [x] (2026-06-15) 위 노트로 묶음 생성 완료. 입력 `out/syndicate/20251121T132839.input.md` → 출력 `out/syndicate/20251121T132839.input.bundle.md`, 8면 전부 통과.
  - 해설 = denote 내부링크 평문화(가든 밖 가독), 원문 = `* 출근길 원문 보존` 그대로(lnkd.in 숏링크 유지), 요약 ko/en.
  - 실측: 블루스카이 en이 가든 URL(49자) 포함 347자로 47자 초과 → en만 최소 절삭(282자)으로 해결. ko 면들은 여유 충분. 요약형은 노트 어투 보존(기계절단 X).
  - 링크드인 본문 링크 0 + 가든 링크 "↳ 첫 댓글" 분리 정상 반영. 전문형은 `─── 원문 ───` 평문 구분선.
  - **전환(2026-07-07)**: 이후 배포는 GLG **손으로 직접** + 해설본은 org 담당자 작성으로 감. 이 묶음 생성기는 필요 시 재사용(당장 정례 배포엔 안 씀).

**링크 질문 해결(2026-06-15) + 구현**: 링크드인 `lnkd.in` 숏링크는 **문제없음**(리다이렉트 래퍼, 목적지 그대로 가든, canonical 수렴 유지). 단 **본문 외부링크 = 도달 -18~60%(2026.3 후 가팔라짐)** — 90만 포스트 연구 확인. → **링크드인 `link=comment`로 구현**: 본문은 순수 날것(링크 0), 가든 링크는 묶음의 "↳ 첫 댓글" 블록을 따로 등록(도달 -5~10%로 급감). article 참조도 가든이 들고 있으니 본문에서 뺀다. cf. 블루스카이/트위터는 가든 URL **전체**가 글자수 차지(자동단축 없음/ t.co 23자). 페북은 일단 본문 링크 유지(개인 프로필 페널티 덜 명확).

### 후속 (자동화)
- [ ] 요약형 글자수 초과 시 매체별 자연스럽게 줄이는 루프(현재 입력 요약 그대로) — 단 취향 보존 원칙 유지.
- [ ] 새 노트 금지·기존 확장 매칭 보조(denotecli/semantic-memory) 스킬 워크플로 연결.
- [ ] API-clean 자동발행 — Threads(`threads_content_publish` 보유) → Bluesky(AT Proto). 읽기/쓰기 스킬 흡수.
- [ ] 네이버/티스토리/개인 페북 브라우저 자동화(`browser-tools`/크롬확장) — 묶음 파일 소비.

> ⚠️ 검토 메모: 면들이 **API-clean(Threads·Bluesky·FB Page·IG) vs 브라우저-자동화-강제(네이버·티스토리·개인FB)** 두 종족. 후속 자동화 시 이 분기 유지. 포맷 규격 변경은 `PLATFORMS` 한 곳만. 문서세트(README/AGENTS/BACKENDS) 동기화 = v2026.6.15에서 완료.

---

## scanbook 진행 현황 — 6권

파이프라인: PDF → ①MinerU(gpu2i 원격) → ②`mineru2org.py`(구조복원+교정+감독형 봉합) → ③ox-epub. 전부 결정론적(org 바이트 동일 재현).

| 책 | 구조 타입 | 봉합 | EPUB | 텍스트 교정 |
|---|---|---|---|---|
| 물질생명인간 | chapters 2단(장/절) | page+samepage 167 | 0/0/0 240KB | ✅ 앎 safe_regex 등 |
| 물리학강의 | 3level(부/강/소절) | page+samepage 430(skip규칙) | 0/0/0 9.9MB | ✅ literal 282 |
| 자연철학강의 | chapsec(장/고정마커절/소절) | **page만**(운문/한문 오염→samepage 제외) 187 | 0/0/0 6.4MB | ✅ literal 159 |
| 물리의정석 | **강+막간(부 없음)** | page+samepage **129**(back_matter 제외 fix) | 0/0/0 4.1MB | ✅ **safe 3+literal 22=45곳** |
| 인공지능시대 | chapters 2단 (**heading 파편 극심**) | 미평가(봉합 off) | **0/0/0 385KB** | ✅ literal 20(가나10+한글7+latin3), candidate 4 보류 |

엔진 핵심(SSOT = `mineru2org.py` + `detect_para_splits.py`):
- 구조 핸들러 3종(chapters 2단 / 3level / chapsec) + chapters 일반규칙(seen_chap 중복장→소절, 강번호줄 드롭, **단일 한글음절 헤딩 강등**=색인 자모 divider)으로 4종 구조 커버. **새 책은 핸들러 안 만들고 config+소규모 일반규칙으로** (GLG 방침: 완전자동화 안 노림, TOC 정본 알므로 정렬은 쉬움).
- **heading 파편 극심한 책(인공지능시대)**: MinerU가 큰 제목 글자를 줄단위로 쪼개 `text_level=1`이 224개(소절 ~58개). mineru2org reconstruct로 복원 불가. **GLG 방침(2026-06-04): 목차 정렬은 정형 패턴 아님 → 범용 mineru2org 에 넣지 말고 책 전용 `scanpdf/work/<book>/assemble.py`**. vision 스켈레톤(`org/*.org` 마스터 TOC)을 정답으로 장 anchor 동기화 + 한글전용 norm(병기 무시) + fuzzy(OCR 1글자) + lookahead 매칭(61/66) + override 3(MinerU가 heading 인식 못한 일반텍스트 소절). **스켈레톤 외 heading은 전부 본문(평문) 아니면 block** — 시→`#+begin_verse`(행바꿈 보존; GLG: "시 heading 두면 org 이상해져"), 번호항목·도식·일화 소제목·맺음말 본문화, 장제목 파편 삭제. 파이프: mineru2org(글/문단/그림/수식/각주 자동) → assemble.py(heading만).
- 감독형 봉합 `_seam_for`: digit-head/caption-head/pageref-tail/enum-circled skip + josa/fusion/mid-어절 seam. **samepage_break는 책별 판단** — 자유형 오염(운문/한문)=카테고리 드롭, 규칙형 오염(캡션/교차참조/박스제목)=skip 규칙 추가. 항상 dry-run `.merges.log` 통독 후 결정.
- `body_bounds`(봉합/탐지 본문범위): back_matter 표제가 `text_level` 헤딩이면 거기서 컷, **아니면(MinerU가 러닝헤드 type=header로만 출력) 그 표제 첫 등장 페이지의 첫 블록 fallback** — 물리의정석 찾아보기 색인+판권이 봉합되던 버그 해소.
- 새 skip/구조/body_bounds 규칙은 공통 SSOT라 **추가 후 커밋된 책 전부 byte-identical 회귀 0 확인 의무** (물리의정석 2차에서 4권 전부 확인 완료).

---

## 다음 한 걸음

### 🎯 메인 작업축 — 한글 텍스트린트 + kime  (상세: 아래 섹션)
연결고리(textlint↔kime) 실증 완료(2026-06-04). 다음 = **양 채우기** → 아래 "한글 텍스트린트" 섹션의 '다음' 참조.
당장 후보: 룰 A(마침표 뒤 공백, `check.mjs` 로직 → 룰화), scanbook `run.sh kospell` 게이트(인공지능시대부터), ko-saisiot `PAIRS` 확장.

### 🔬 작업축 — Upstage 채택 판정 — **이슈 #5** (체크리스트 SSOT는 이슈)

**용어 고정**: `물질생명인간-epub.org` 는 **vision silver**(gold candidate)다. absolute gold 아님 —
그게 틀린 자리에서는 맞게 읽은 엔진이 벌점을 받는다. 사람이 페이지 이미지로 판정을 마친 구간만
**adjudicated** 라 부른다. `vision-gold 기준 CER` 과 `adjudicated CER` 을 섞어 쓰지 말 것.

**계측기(2026-07-30 수정 완료)** — 서사·근거는 봇로그 `20260606T130306`, 여기 다시 적지 말 것.
- `diff_review.normalize()` 대칭 원칙 4종(각주 본문 보존 / 곡선따옴표 / heading 마커만 / 이미지·표 태그).
  이 규칙 깨면 엔진 비교 숫자가 통째로 무효다. 소스 주석이 SSOT.
- `./run.sh cer-eval` = 정량 CER. projection 3종을 **함께** 볼 것 — 각주 포함 여부로 순위가 뒤집힌다
  (body: Upstage 4.127% < MinerU 4.280% / body-no-fn: MinerU 2.869% < Upstage 5.661%).
  `body` 가 이 비교의 맞는 축(`body-no-fn` 은 각주를 놓친 엔진을 상대적으로 유리하게 만든다).
- 쪽번호·러닝헤드는 책마다 달라 `--noise` 로 선언한다. 하드코딩 금지.

**엔진 실패 성격 (이 구간 실측)**: MinerU = **누락**(각주 114자·경험조건 86자·직관의공리 39자),
Upstage = **환각**(`chart_recognition` 켜진 상태에서 도식→`0.08/0.28/0.47` 표 생성) + 쪽번호/러닝헤드.
한 숫자로 합치지 말고 ① char CER ② footnote handling ③ structure hazard 로 나눠 볼 것.

**다음 한 걸음**
1. [ ] **adjudicated micro-gold** — 충돌 1,430개 중 큰 블록 전수 + 무작위 100~200 + equal 구간 30~50
   spot-check(둘 다 틀린 자리를 잡으려면 equal 도 봐야 한다). silver 가 틀린 자리는 silver 를 고친다.
2. [ ] **재측정** — adjudicated 축으로 `cer-eval` 재실행 → #5 채택 판정.
3. [ ] **`chart_recognition=false` 재호출** — 물질생명인간 p60–76. 환각 소거 확인(GPU 불요).
4. [ ] **결정성** — 동일 요청 2회 diff. PaddleOCR-VL `알갱이/알깡이` 비결정성 전례 있음.
5. [ ] **OCR confidence PoC** — `literal` 282건(물리학강의)을 정답지로 confidence 임계값의 재현율/정밀도.
   성공 시 `engine_vote.py`(3엔진 교차투표) 구상을 단일엔진 confidence 로 대체 가능 → 아래 6번도 불요.
6. [ ] **`deferred` — 다른 5엔진 재측정.** #5 blocker 아니다(GPT 교차검토 2026-07-30). 2026-06-06
   측정 기록은 보존하되 raw artifact 부재 = **정량 재현성 debt**. 6엔진 순위표를 정량으로 다시
   주장하거나 tool base 를 MinerU 에서 바꿀 때 재측정한다. 그전엔 표를 "2026-06-06 기록 기반
   상대비교 + Upstage 1차 스크리닝"으로만 인용할 것.
   - ⚠️ "5권이 MinerU 로 잘 빌드됐다"는 **MinerU 가 충분한 production base** 라는 근거일 뿐,
     PaddleOCR-VL 도구모드 측정이 무가치했다는 뜻이 아니다. 이 논거를 세게 쓰지 말 것.

### scanbook — 안정화, 저우선 후속
- [ ] **인공지능시대 char 잔여 4건** (oracle 없어 보류, `.candidates.log`): `섬ピ`/`바WWW하게`(L476)/`'WWW'를 다했나`(L556)/`되Mrkm되어`. 교정어 미상 → DeepSeek-OCR 의심페이지 대조 or reading-pass.
- [ ] (선택) 인공지능시대 para-splits 평가 → 봉합 on 여부 (현재 봉합 off).
- [ ] **물리의정석 3차** (저우선): 서문 추가(body_start→`최소한의 이론`, 서문 2항 chapters, `차례` TOC 드롭; 서문에 `Most지→많지` 잔존), 전수 reading-pass(DeepSeek 대조), eq_interrupt 별행화(현 렌더 정상, 시각만).

### 백로그
- [ ] (선택) 봉합 워크플로 스킬화 — 리스트→봉합→로그검수→환류 루프.
- [ ] (선택) `scanbook/eval/` — 4엔진 총교정비용 점수표(MinerU vs DeepSeek-OCR vs **PaddleOCR-VL** vs **GLM-OCR**). 벤치는 항상 **물리학강의 5강(PDF p121–137)** 동일구간(= DeepSeek 비교 때 쓴 구간).
  - ⬆️ **이 항목은 위 "🔬 Upstage 채택 판정" 작업축이 흡수한다** — 거기 1·2번(adjudicated micro-gold + 재측정)이 곧 이 점수표의 실체. 5엔진 재측정분은 같은 곳 6번에서 `deferred`. 별도로 착수하지 말 것.
  - **⚠️ eval 설계 원칙(GLG 2026-06-05)**: 후처리(구조복원+교정+감독형 봉합)는 우리가 결정론적으로 **소유**한다 → 엔진은 **우리가 못 고치는 부분 = raw OCR 글자/레이아웃 충실도**로만 줄세운다. 엔진이 뱉는 markdown 구조 예쁨(heading/표/reading order)은 어차피 mineru2org/assemble에서 재구성하므로 **점수에서 제외**. 메트릭 = 글자 오독(literal/safe_regex 발생수) + 띄어쓰기 붕괴 + 도판 asset(픽셀·bbox) 품질. 목적은 "문서 보면서 custom하게 org 생성".
  - **⚙️ 모델 layer vs 도구 layer 구분 (2026-06-06 측정 결론 — GLG 핵심질문 "MinerU가 모델로서/도구로서 의미있나")**: 엔진은 **2겹**이다. 비교도 2층으로 나눠야 공정.
    - **모델**(페이지→텍스트): MinerU2.5-VLM / PaddleOCR-VL / DeepSeek-OCR / GLM-OCR. 글자정확도 경쟁.
    - **도구**(layout + **asset 픽셀크롭** + **수식 LaTeX 인식** + content_list 구조라벨): MinerU pipeline / PaddleOCR **PP-StructureV3**.
    - **작업별 최강(물리학강의 5강 실측)**: 이미지 픽셀크롭 = **MinerU 유일**(9개 `.jpg`/전체 376, caption 분리) · 수식 LaTeX = **MinerU 유일**(`$$2\mathrm{H}_2+\mathrm{O}_2\rightarrow$$` vs PaddleOCR-VL `2H2+O2` 평문화·아래첨자 손실) · 구조라벨(header17/page_number17/caption/footnote) = **MinerU content_list 유일** · 본문글자 = **PaddleOCR≳DeepSeek>MinerU**(MinerU `mosaic`/`焮` 환각) · 고유명사안정성 = **DeepSeek>MinerU(일관오독)≈Paddle(분산오독)**.
    - **결론**: MinerU는 **모델로선 약하나(글자·환각 열위) 도구로선 base 유지 가치 압도** — 그림·수식 책에서 모델직결은 픽셀/LaTeX/구조를 원천적으로 못 얻어 탈락. **조합 = MinerU(도구) 골격 + 더 정확한 모델을 targeted oracle 로 글자 오독만 덮어쓰기**(스킬 "best of both" 측정 재확인).
    - **✅ "도구 대 도구" 측정 완료(2026-06-06)** — gpu3i tmux:ppserve :8118 PaddleX `/layout-parsing`(nixos 담당, korean_PP-OCRv5_mobile_rec). 클라 `scripts/ppstructure_client.py` + `run.sh ppstructure-parse`(터널 8118). 산출 `ppstructure-out/`.
      - **PP-StructureV3 = MinerU 도구 동급**: 구조라벨 image 9=9·formula 1=1·figure_title 8·paragraph_title 3·number 17, asset크롭 10, 수식 **인라인까지** LaTeX(`$$2H_{2}+O_{2}\rightarrow$$`+`$(H_2)$`), 표 SLANet. **MinerU 도구 유일성 깨짐** — 대안 생김.
      - **단 텍스트모델(mobile rec) 약점**: **띄어쓰기 붕괴 공백비율 0.120**(vs PaddleOCR 0.228/DeepSeek 0.211, 정상~0.15+) = PP-OCR 고질. 환각은 없음(MinerU mosaic/焮 대비 우위). 고유명사: 돌턴 6/6✓·찐빵✓(DeepSeek 돌탄/Paddle 전빵 깨진 곳 맞힘), 톰슨 통슨2/톰슨2, 굽은→급은.
      - **🔗 구조적 연결**: 띄어쓰기 붕괴 복원 = **kime(형태소) 역할** → **scanbook ↔ textlint-ko 두 작업축이 만남**. PP-StructureV3 채택의 전제 = kime 띄어쓰기 복원. (nixos 담당도 "후처리가 복원"이라 명시)
      - **4엔진 톰슨 4변형**(톈슨/톰슨/톱슨·통순·통슨/통슨) → multi-engine voting 탐지기 더 강력(돌턴은 DeepSeek만 틀려 3:1).
- [x] **PaddleOCR-VL 연결 완료**(2026-06-06). gpu3i:8000 vLLM(served `paddleocr-vl`). 클라 `scripts/paddleocr_vl_client.py`(DeepSeek 클라 기반, 순수 OCR raw md, grounding/asset 없음, `--strip-page-num`) + `run.sh paddleocr-parse`(로컬 8001→gpu3i:8000 터널, 8000=DeepSeek 회피). 프롬프트 `OCR:`(="Convert to markdown" 동일출력). 17p/26.8s.
  - **1차 공정평가(물리학강의 5강 p121–137, vs MinerU base)**: ① **본문 글자정확도 PaddleOCR > MinerU**(MinerU `지焮지만`한자환각·`웹만큼`·`볼렸`·`쏘깔` vs Paddle `지녔지만`·`웬만큼`·`불렀습니다` ✅). ② **환각 차이가 결정적** — MinerU 톰슨→`mosaic`(영어환각)·한자`焮` **원문에 없는 토큰 생성**(OCR 치명) vs Paddle 환각 없이 음절치환만(`전빵`/`조갤`)→교정추적 쉬움. ③ **단 Paddle 약점=고유명사 분산+비결정성**: 톰슨 `톱슨/통순/통슨/톰슨` 4변형, **temp=0인데 `알갱이`/`알깡이` 호출마다 갈림**(vLLM greedy 불안정, seed/enforce_eager 서빙설정 의심—nixos 담당 확인필요). 슈뢰딩거는 MinerU 완벽 vs Paddle `슈퇴당거`. cf. "일관오독<분산오독" 교정비용 원칙.
  - 잠정순위(이 구간 raw): 본문 `Paddle≳DeepSeek>MinerU`, 고유명사안정성 `DeepSeek>MinerU(일관)≈Paddle(분산)`.
  - 산출: `paddleocr-out/물리학강의001/물리학강의001.md`. 평가 끝나면 `./scripts/vllm-serve.sh gpu3i paddleocr-vl stop`(hej-nixos-cluster).
  - **DeepSeek 5강 재측정 완료(2026-06-06, `deepseek-out/`)**: 톰슨 5/5·찐빵 정확(MinerU/Paddle 다 깨진 걸 맞힘), 수식 `\[2H_2+O_2\rightarrow2H_2O\]` LaTeX ✅, **단 돌턴→`돌탄`×4 약점**, 이미지 8블록 bbox만(픽셀 없음=MinerU 유일성 유지), 구조 grounding(text47/sub_title3/image_caption7/equation1).
  - **🔑 최대 발견 — 엔진별 오독 비중첩 → 3엔진 교차 = 고유명사 오독 자동탐지기**: 톰슨(MinerU·Paddle✗/DeepSeek✓)·돌턴(DeepSeek✗/MinerU·Paddle✓)·슈뢰딩거(Paddle✗/타✓). **3엔진 불일치 지점 = OCR 오독 의심점** → 사람 reading-pass로 찾던 고유명사 오독을 **multi-engine voting 으로 기계가 교정후보 자동생성**. 스킬 "consistency≠accuracy"의 역(逆)활용(한 엔진 반복오독은 못 잡지만 엔진간 불일치는 신호). **차기 도구 후보: `scripts/engine_vote.py`(3엔진 같은구간 정렬→불일치 토큰→candidate 교정 제안)**.
  - **다음**: ① ✅ PP-StructureV3 측정완료(위 모델/도구 블록). ② 비결정성 nixos 담당과(seed 고정 요청). ③ GLM-OCR(transformers≥5.0 풀리면, 프로파일 준비됨). ④ **engine_vote 탐지기 PoC**(4엔진 정렬→불일치 토큰→교정후보, 톰슨 4변형이 실증). ⑤ **kime 띄어쓰기 복원 PoC**(PP-StructureV3 0.120 붕괴 입력 → textlint-ko 복원, 두 작업축 연결점).
- [x] **GLM-OCR 측정완료**(2026-06-06). gpu3i:8101 vLLM(격리 venv: vllm 0.22 + transformers 5.10, nixos 담당). 별도 클라 안 만들고 **paddleocr 클라 재사용**(`--url …:8101 --model glm-ocr --prompt "Text Recognition:"`). 산출 `glm-out/`.
  - **⚠️ 결과: 한국어 스캔책 부적합** — OmniDocBench v1.5 **94.6%(5엔진 SOTA 1등)** 인데 5강 17p에서 **돌턴/톰슨/볼츠만 정상표기 0건**(전멸: 톰슨→통속, 데카르트→대칭르트, 볼츠만→불초만), **한자환각**(磊嚣螽), 띄어쓰기만 정상(0.218). **OmniDocBench ≠ 한국어 충실도의 결정적 반례** — "MEASURE first" 입증. 영문 문서엔 SOTA일 것. 전용 클라/run.sh 보류(한국어 탈락 → 인프라 불필요).
  - **5엔진 한국어 본문 최선 = DeepSeek-OCR / PaddleOCR-VL**(글자 우수+띄어쓰기 정상). GLM 제외, PP-StructureV3는 도구로만(kime 전제).
- [x] **🏆 PaddleOCR-VL 도구모드 = 단일 최강 발견**(2026-06-06, GLG "vl 우리도 해본거 아닌가" → 모델모드만 본 것). gpu3i:8119 PaddleX `/layout-parsing`(nixos 담당). **모델모드(:8000 vLLM `/v1/chat`)와 같은 모델·다른 서빙** → ppstructure 클라 재사용(`--url …:8119`). 산출 `vltool-out/`.
  - 결과: **띄어쓰기 0.202**(PP mobile 0.120 붕괴 해결) + **asset 12** + **구조 9종**(vision_footnote/display_formula/reference_content) + **돌턴6·볼츠만4·굽은✓**(GLM/DeepSeek/MinerU가 깨먹은 곳 맞힘). **MinerU 환각·PP 띄어쓰기붕괴·GLM 한국어전멸 3대 약점 동시 회피.** 약점: 느림 8.5s/p(MinerU 빠름), 톰슨→통슨(고유명사 oracle/voting 보완).
  - **decision(SKILL 반영): tool base = PaddleOCR-VL 도구모드(:8119), MinerU = 빠른 대안 base.** 같은 모델도 서빙(모델 vs 도구)으로 갈린다 — 오늘 최종 교훈.
- [ ] DeepSeek-OCR 클라 개선(필요시): `## ##` strip, bbox 캘리브레이션, 띄어쓰기 붕괴 탐지.

> 완료(상세는 커밋 history + 위 엔진핵심): 물리의정석 2차(2026-06-04, 봉합검증+body_bounds fix+교정45), 인공지능시대(2026-06-04, 책전용 assemble.py heading복원 + 각주 orphan fix[4권 회귀 0 확인] + char 1차 20곳 + EPUB 0/0/0).

---

## 한글 텍스트린트 + kime (신규 작업축 — 2026-06-04 착수, 연결고리 완성)

**무엇**: 한국어 글 린터를 memex-kb 안에서 self-contained 로 새로 짓는다. textlint(Node) + **kime(Kiwi 형태소)**.
형태소 분석이 해자 — regex만인 Vale 는 한국어 조사/어미 오탐에 익사한다(GLG 2023 `[[denote:20231108T061821]]`).
kime 가 품사를 줘서 "속도가"의 `가`(조사)·"거리이다"의 `이다`(계사)를 명사로 오인하지 않는다.

### ⚠️ 방향 고정 — 다음 세션이 또 헷갈리지 말 것 (2026-06-04 실제로 헷갈렸음)

> **함정**: `~/repos/gh/koprfrdr` 를 열어보면 **거의 완성된 textlint preset**(prh 5,817 + ko-morpheme 1,022 +
> kiwi 토큰매핑)이 나온다. "이게 베이스네, 이걸 쓰면 되겠네" 라고 착각하기 쉽다. **아니다.**
>
> - koprfrdr = **ychoi-kr 포크, LICENSE 없음, 규칙 JSON/prh = ychoi 데이터**. 공개 리포로 못 옮긴다.
> - GLG 결정(숙고 끝): koprfrdr **베이스로 안 씀 / 담당자 안 세움**. memex-kb `textlint-ko/` 에 **새로**.
> - koprfrdr 는 **레퍼런스 only** — 볼 가치: `scripts/kiwi_token_map_extended.json`(세종태그 매핑),
>   규칙 카테고리 분류, `kiwi-wrapper.ts`/`rule-matcher.ts`(이건 GLG 자작 글루라 ychoi 데이터 0 → 참고 깨끗).
> - 규칙 = 국립국어원 공개규범 + **GLG 실증(scanbook safe_regex/literal)** 으로 처음부터 세종태그로. ychoi 포팅 ❌.
>
> **kime ≠ dictcli 의 kiwi.** dictcli 는 kiwi-java(JNI)+JVM+clojure 라 무겁고 복잡. memex-kb 는 **kiwi-nlp
> (npm, C++→WASM, JVM 0)** 로 가볍게. 모델은 `~/repos/3rd/Kiwi/models/cong/base`(GLG가 lfs pull) 를 주입,
> 리포에 안 담음. 이게 GLG가 말한 "C++라 빠르게 가볍게 연결".

### ✅ 이번 세션 한 것 — 연결고리(textlint ↔ kime), 린하게

양(룰 개수)이 아니라 **연결**에 집중. `memex-kb/textlint-ko/` (검증 전이라 신규 리포 ❌, 여기 안에 lean):

```
textlint kernel ─┬ lint → report(file:line:col)   ✅ 실증
                 └ fix  → 자동교정 output           ✅ 실증
   ↓ 룰 객체 직접 주입
 rules/ko-saisiot.mjs  (TextlintRuleModule {linter,fixer}, async)
   ↓ await
 kime.mjs  (싱글톤: getKiwi/tokenize/isNoun)
   ↓
 kiwi-nlp WASM(C++) + cong 모델 → 세종 품사 토큰
```
- 파일: `kime.mjs`(공유 백엔드), `rules/ko-saisiot.mjs`(룰 1개), `run-textlint.mjs`(kernel 드라이버),
  `probe.mjs`/`check.mjs`(형태소 실증), `package.json`(kiwi-nlp+textlint), `.gitignore`(node_modules 제외).
- 실증: `초기 값→초깃값` 등 lint 3건 + fix 정확, **`속도가`/`거리이다` 오탐 0**(kime POS 검증).
- flake.nix 에 `pkgs.nodejs` 추가(textlint 15.x CI 매트릭스 [20,22,24] 검증). `nix develop` → node v24.18.0.

### 다음 (양 채우기 = 이후, 병렬 가능)

- [ ] **CLI 패키징(Phase 1.5)**: `npx textlint --rulesdir` 가 ESM `.mjs` 룰을 안 잡음("No rules found").
  진짜 `npx textlint` UX엔 `textlint-scripts build`로 CJS 빌드 or 패키지화 필요. (지금은 kernel 드라이버로 충분.)
- [ ] **룰 A 추가**: 마침표 뒤 공백(regex, kime 불요, 결정론). 물리의정석 org 실측 43곳. `check.mjs` 에 로직 있음 → 룰화.
- [ ] **양 채우기(병렬)**: ko-saisiot `PAIRS` 확장, morpheme-match 엔진(azu `textlint-rule-morpheme-match` 한국판),
  국립국어원 규범 규칙. **구조 스타일** = textlint 공식(`src/index.ts` TextlintRuleModule + `textlint-tester` valid/invalid
  + `textlint-scripts`), 조합은 preset(`{rules, rulesConfig}` + 룰키==설정키 불변식 테스트). 모노리포: 지금 **lean
  단일 패키지**, Phase 2 졸업 때 pnpm-workspace(catalog/lerna)로 쪼갬.
- [ ] **scanbook 연동**: `run.sh kospell <file>` = 한국어 산문 QA 게이트. OCR 비단어 깨짐(쏸/옵긴이)은 내 방법
  (merges.log+의심음절), 표준 띄어쓰기/사이시옷은 kospell — 상보적. 인공지능시대(6권)부터 게이트.
- [ ] **Phase 2 졸업(IF 검증됨)**: 공개 `hangul-textlint` 리포로 추출, README 에 ychoi-kr/wikidocs+국립국어원 출처 크레딧. 그때 신규 담당자.

**레퍼런스 경로**: `~/repos/3rd/textlint`(공식 모노리포 — packages/, textlint-scripts, textlint-tester, pnpm
catalog), `~/repos/3rd/textlint-rule-preset-ja-technical-writing`(preset 조합 스타일), `~/repos/3rd/Kiwi`(C++ 소스
+cong 모델, wasm 바인딩), `~/repos/gh/koprfrdr`(레퍼런스 only ⚠️위 함정), `~/repos/gh/dictcli`(kiwi-java 무거운 길 — 안 감).

**GLG 4년치 사고**: `[[denote:20240923T220612]]`(textlint/vale 한글), `[[denote:20240123T173354]]`(린터 메타),
`[[denote:20231108T061821]]`(Vale 형태소 한계), `[[denote:20230707T095700]]`(한글 textlint 플러그인).

---

## 인프라 메모

- **flake.nix nix-ld 자립**(2026-06-04): MinerU 클라(numpy/opencv manylinux wheel)가 `nix-ld.libraries=[libcap]`만인 호스트에서 `libstdc++/libz` 부재로 실패 → flake shellHook이 `MINERU_LD_LIBRARY_PATH = makeLibraryPath [stdenv.cc.cc.lib zlib] + nix-ld path` export, run.sh mineru 명령을 nix develop 안에서 그 변수로 실행. 호스트 nix-ld 설정 무관 자립.
  - **nodejs 추가 완료**(2026-06-04, 한글 텍스트린트 작업축): 같은 flake buildInputs 에 `pkgs.nodejs`. textlint/kiwi-nlp 는 npm 으로 `textlint-ko/` 안에서(nix 엔 런타임만 — 가볍게). kiwi 모델은 `~/repos/3rd/Kiwi/models/cong/base` 외부 주입(리포에 안 담음). 외부 의존 0 유지.
- **nixpkgs 26.05 이관**(2026-07-28): `python312`/`nodejs_24` 핀 → `python3`/`nodejs`(채널 기본 추종). 실측 Python 3.13.14 / Node v24.18.0 / pandoc 3.7.0.2. 버전 핀을 다시 박지 말 것 — 채널 올릴 때마다 같은 작업 반복된다.
  - **부작용 1건 — mineru-client venv 파손 → 복구 완료**(2026-07-30). `.venv/bin/python` 이 옛 `python3-3.12.13-env` store path 를 가리켰는데 채널 이관으로 GC → `bad interpreter`. **서버가 떠 있어도 파싱 불가**였다. 원인은 `mineru-client/pyproject.toml` 의 `requires-python = ">=3.10,<3.13"` 상한(옛 flake python312 에 맞춘 값). mineru 는 3.2.1 부터 이미 `<3.14` 지원 → **상한만 `<3.14` 로 풀고 재빌드**, 패키지 버전은 3.2.1 그대로(업그레이드 0).
  - **재빌드 규칙 — 관리형 CPython 금지**: `UV_PYTHON_DOWNLOADS=never` + `--python "$(command -v python3)"` 로 **nix 채널 파이썬에 붙인다**. uv 가 자기 CPython 을 따로 받으면 26.05 와 이중 저장이라 용량이 샌다(GLG 방침). 검증: `.venv/bin/python → …python3-3.13.14-env`, `import cv2, magika` OK, `판권지.pdf` 4쪽 13.4s 엔드투엔드 통과.
  - **다른 언어별 venv/node_modules 도 같은 파손 가능성** — 채널 올린 뒤 store path 를 박아둔 산출물은 전부 의심 대상.
- **원격 서버**(nixos 담당): MinerU = gpu2i tmux **`mineru`** :30000. DeepSeek-OCR = gpu1i tmux `deepseek-ocr` :8000. `run.sh mineru-parse`/`deepseek-parse` 가 터널 자동.
  - ⚠️ **tmux 세션명은 `mineru-vllm` 아님** — 2026-06-06 범용 런처(`vllm-serve.sh`) 흡수로 **프로파일명 = 세션명**이 됐다. 옛 이름으로 grep 하면 빈 결과 → "서버 죽었네" 오판(2026-07-30 실제 발생).
  - 기동/정지(operator에서, `~/repos/work/hej-nixos-cluster`): `./scripts/vllm-serve.sh gpu2i mineru {start|status|stop|logs}`. 프로파일 = `scripts/vllm-models/mineru.env`(함정 주석 포함), 구 `serve-mineru.sh` 는 deprecated.
  - ⚠️ **GPU 16GB 배타적** — 상주 `vllm-api`(Qwen2.5-7B-AWQ :8000)가 15GB를 먹어 런처가 `exit 1` 로 막는다. 스왑 필요: `sudo systemctl stop vllm-api` → mineru start → 작업 후 `stop` + `sudo systemctl start vllm-api`. **sudo 는 패스워드 필요 = GLG 손**(에이전트 불가).
- **빌드**: `nix develop --command ./run.sh org2epub-build` (zip/unzip 필요, flake에 포함). ltximg는 빌드캐시(gitignore) — RSC-007 시 `rm -rf ltximg *.epub` 후 재빌드.

---

## 은퇴/기록

- vision/Opus 전체전사 은퇴(oracle로만 비교). tesseract/ocrmypdf, marker/surya 제거. 살아남은 QA = `diff_review.py`(`./run.sh diff-review`, 엔진무관).
- **HWPX 직접 조작 폐기**(2026-07-28): `hwpx2org/`, `orgadoc2odt/_legacy/`, flake `python-hwpx`(+`lxml`) 제거. 한글 산출물은 **Org → ODT → DOC → 한글에서 열어 HWP 저장** 한 경로만. 서식 보존하려 템플릿 XML 패치하는 방식은 유지비가 회수를 넘었다 — 재도입 금지. `proposal-pipeline` 의 `:HWPX_IDX:` 는 평문 org 속성이라 무관하게 살아있다.
- ox-epub는 `~/repos/gh/ox-epub` 포크(EPUB3 네이티브+headless). memex-kb 내부 후처리(`epub_upgrade.py`/`org2epub.el`) 재도입 금지. SVG 수식 대문짝 버그 = ox-epub CSS `max-width:90%;height:auto`로 해결됨.
- scanpdf = nested private repo, remote `work` Forgejo `glg-bot/scanpdf`.
