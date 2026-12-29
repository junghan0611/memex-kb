# Changelog

All notable changes, tracked by CalVer date tags.

## Unreleased

## v2026.12.29 — MinerU 4 on local CPU + NEXT cleanup

- Moved scanned-book parsing from MinerU 3.2.1 on the gpu2i vLLM server to MinerU 4.5.6 on the local CPU, at about one minute per page. `MINERU_SERVER_URL` remains as an optional external VLM endpoint; the SSH tunnel is gone.
- Added `scripts/mineru_parse.py`, which keeps the existing output layout (`<book>.md`, `_content_list.json`, JPEG crops) now that the MinerU 4 CLI no longer writes it, and refuses the `basic` tier because its small OCR model cannot read Hangul.
- Taught the paragraph merge pass in `mineru2org.py` to repair the spaces MinerU 4 inserts when it joins Korean paragraphs across pages. Output for the five existing books is byte-identical.
- Repaired the MinerU environment for Python 3.14 (NixOS 26.11) and made `env-check` report a broken one.
- Corrected the `env-check` advice for an expired Threads token: it needs a new short-lived token and an exchange, not a refresh. Refreshed the Threads aphorisms archive to 460 posts.
- Closed the Upstage evaluation without adopting it.
- Folded the Infinity Machine chapter-dispatch lessons into the `booktrans` skill, and closed the book after its read-through.
- Reduced `NEXT.md` to the current step; durable notes moved to the `scanbook` skill and `textlint-ko/README.md`.

## v2026.12.24 — Infinity Machine Korean translation completed

- Published the first booktrans vocabulary asset: the Korean glossary for Sebastian Mallaby's *The Infinity Machine* (67 terms, `docs/vocabularies/`), a reusable public term list covering person names, organizations, and recurring technical terms with full/short surface-form pairs preserved.
- Completed the Infinity Machine Korean listening edition: introduction + chapters 1–20 + epilogue + acknowledgments, watermark-free, EPUBCheck-clean with 619 footnote pairs and a 23-entry TOC. Translation bodies stay in private artifacts; only the term list is public.
- Verified the upstream `merge_and_build` full-book path end to end for the finished book: manifest-complete merge with preserve-semantics back-matter copies, and Calibre docx/epub/pdf all built clean.
- Proved in practice (skill patch pending): chapter-batch dispatch via headless `claude -p` workers, footnote-citation planner-noise triage, cross-worker name-rendering presearch, and glossary spacing-canonical reconciliation before build.

## v2026.12.23 — Chapter-based book translation + NixOS 26.11

- Documented chapter-sized translation assignments with per-chunk output and repair, and added a README entry point for `booktrans`.
- Added a bounded partial EPUB review path with chapter navigation, footnote validation, and listening in a phone reader. Book sources and translated artifacts remain private.
- Aligned the root development flake's nixpkgs revision with NixOS 26.11.

## v2026.9.20 — Book translation calibration + source-independent Org rendering

### Org rendering

- Added the repo-local `org-rendering` skill for PDF, EPUB, and HTML sources:
  source evidence is classified into a structural intermediate representation
  before common Org rendering, so prose reflow cannot flatten footnotes,
  bibliography, index, figures, lists, or uncertain material.
- Documented reusable `F4` page-footnote, `B1` hanging-indent bibliography,
  and `X1` multi-column index patterns, including the requirement to compare
  PDF indentation against a page/column baseline rather than an absolute x
  coordinate on facing pages.
- Added an AGENTS entry making `org-rendering` the output-structure companion
  to `scanbook` acquisition and the existing `epub2org` conventions.

### Book translation

- Established the upstream-first book translation boundary: translation work
  remains in the pinned `translate-book` application and private artifacts,
  while memex-kb owns the operating philosophy, book charter, vocabulary
  handoff, and quality decision surface.
- Added the canonical book charter and sequential translation PM skill, then
  recorded OMP calibration policy from the first *The Tao of Physics* chunks.
  The throughput rail remains deliberately paused pending GLG's quality
  judgment or a real Chapter 1 EPUB/TTS listening pass.

### Document ingestion and QA

- Added Naver Blog category hierarchy collection and focused image-root
  capture; fixed resume matching, legacy pre-2015 body fallback, entity
  handling, and empty-paragraph cleanup.
- Corrected asymmetric normalization in `diff-review` and separated measured
  CER evaluation from transcription conflict review.
- Refreshed the Threads aphorisms archive and added token-expiry recording and
  remaining-days warning.

## v2026.7.28 — Interactive paper capsules + nixpkgs 26.05 + HWPX retirement

### Anthropic paper2org — interactive capsules

- Added `paper2org-capsule`: a headless Chrome CDP sweep (no Playwright, zero npm dependencies) mirrors every same-origin asset a Distill paper fetches at runtime — `bundle.js`, parquet, json, css — into `capsule/`, with `capsule-manifest.json` recording sha256, byte size, and content type per asset. The default `--serve-check` re-sweeps the local docroot and asserts zero external requests, so offline completeness is proven rather than assumed.
- Added `paper2org-interactive` (`anthropic_paper_to_org.py --interactive`): Org stays the SSOT and pandoc alone — no LaTeX, Typst, or Quarto — produces a document whose interactive figures hydrate offline. Interactive figures are preserved as verbatim `<figure data-fignum>` outerHTML inside `#+begin_export html`, protected before math and citations so figcaption custom elements stay pristine. The source head runtime becomes `#+HTML_HEAD_EXTRA`, and the `<d-article>` / `<d-contents>` wrappers are Org raw blocks, leaving zero pandoc template files. KaTeX is served locally from `/anthropic-serve/katex/`.
- Fixed prose column clipping in interactive exports: pandoc's default `body{max-width:36em}` caged the distill `d-article` grid. A final reset style block releases only the document-width constraint (article 576 → 1855 px) while keeping distill grid and figure CSS intact.
- Verified the J-space paper end-to-end: capsule of 219 files / 11.3 MB with 0 external and 0 failed requests, offline re-sweep passing, and an interactive export with 0 external requests, 0 console errors, 39 parquet files fetched locally, and 3-way figure parity (source 84 == Org raw blocks 84 == exported HTML 84).
- Documented both commands in AGENTS and the `anthropic-paper2org` skill. Capsule and export artifacts stay under `out/` (gitignored; source copyright remains Anthropic's).

### Nix environment

- Migrated the flake to `nixos-26.05` (Python 3.13.14, Node v24.18.0, pandoc 3.7.0.2).
- Replaced the pinned `python312` and `nodejs_24` with `python3` and `nodejs` so the shell follows the channel default instead of drifting from it.
- Replaced the stale `hwpx2asciidoc/` hints in the shell banner with the live Org → ODT commands.

### Removed — direct HWPX manipulation

- Removed `hwpx2org/`, `orgadoc2odt/_legacy/`, and the `python-hwpx` flake derivation together with its `lxml` dependency. No other code in the repository imported lxml, and the only live consumer was a single Org → HWPX writer untouched since 2026-02-05.
- Korean HWP deliverables now travel one path: **Org → ODT → DOC → open in 한글 → save as HWP**. Patching HWPX template XML to preserve formatting cost more than it returned.
- `proposal-pipeline` still parses the `:HWPX_IDX:` Org property. It is a plain text attribute and has no dependency on the removed library.
- Synchronized README, AGENTS, BACKENDS, DEVELOPMENT, and `orgadoc2odt/README.md` with the reduced surface.

## v2026.7.7 — Anthropic paper2org exports + ROSSE handoff

### Anthropic Distill papers

- Added `paper2org`: Anthropic Distill HTML (`transformer-circuits.pub`) → reproducible Org capture with preserved LaTeX math, org-cite citations, footnotes, static PNG figures, and interactive-figure source links.
- Added `paper2org-html`: Org → Pandoc citeproc HTML with rendered author-year citations, a CSL bibliography, MathJax, and static image references.
- Added `paper2org-pdf`: Org → acmart PDF through an acmart bridge, Emacs batch export, TeX Live, BibTeX, and natbib citations.
- Restored resolvable figure references from source `data-fignum` metadata before HTML/PDF export.
- Added and hardened `.claude/skills/anthropic-paper2org/SKILL.md` as the operating guide for the proven command set and validation checks.
- Verified the J-space paper end-to-end: Org capture with zero leftover sentinels, HTML with 173 CSL bibliography entries, and a 93-page acmart PDF.

### ROSSE syndication

- Added LinkedIn `link=comment` output so the garden link can be posted as a first-comment block while keeping the body link-free.
- Documented the current hand-publishing mode and kept the existing syndication bundle generator ready for later reuse.

### Docs

- Updated README and AGENTS surfaces for the paper2org command set.
- Trimmed completed paper2org work from NEXT while leaving only consumer handoff and optional follow-ups.

## v2026.6.15 — scanbook 5권 + OCR 멀티엔진 + ROSSE 배포

### ROSSE 배포 (syndicate, 이슈 #4)

- **`syndicate` 스킬 + 묶음 생성기**: 가든 canonical 노트 1개 → 매체별 복붙용 포맷 묶음 1파일. 원문형(페북·링크드인)/전문형(네이버·티스토리)/요약형(스레드·트위터·블루스카이·인스타) 3종 클래스. 개인 프로필 발행이라 공식 쓰기 API가 막혔거나 없음 → 복붙·브라우저 클로드 소비 1차. `scripts/syndicate.py`의 `PLATFORMS` dict가 포맷 규격 런타임 SSOT, `.claude/skills/syndicate/`가 운영 SSOT, autholog 노트 `20250324T110312`가 전략 SSOT.
- `./run.sh syndicate` / `syndicate-specs` 명령, 입력 예시 `samples/syndicate-sample.md`.

### Scanbook / OCR 파이프라인

- **감독형 page-split 문단 봉합**: `detect_para_splits.py` 탐지기 + `mineru2org.py` `_seam_for`(josa/fusion/mid-어절 seam, digit/caption/pageref/enum skip). 책별 samepage 판단(자유형 오염=카테고리 드롭, 규칙형=skip 규칙). 5권에 적용.
- **구조 핸들러 확장**: 3-level(부/강/소절), chapsec(장/고정마커절/소절), chapters 2단 + 일반규칙(중복장→소절, 강번호줄 드롭, 단일 한글음절 헤딩 강등). `body_bounds` back_matter fallback, structural-label skip 규칙, demath.
- **5권 전사 완료** → clean EPUB(epubcheck 0/0/0): 물질생명인간·물리학강의·자연철학강의·물리의정석·인공지능시대. 인공지능시대는 heading 파편 극심 → 책 전용 `assemble.py`.
- **OCR 멀티엔진 평가**: DeepSeek-OCR / PaddleOCR-VL / PP-StructureV3 / GLM thin-client. 모델 layer(글자정확도) vs 도구 layer(layout·asset픽셀·수식LaTeX·구조라벨) 2층 비교. 벤치 = 물리학강의 5강 고정구간.
- flake: ox-epub 패키징용 zip/unzip, nodejs_24.

### textlint-ko

- **textlint ↔ kime 연결고리** 실증 — 띄어쓰기 붕괴 복원(형태소)이 scanbook PP-StructureV3 채택의 전제로 두 작업축이 만남.

### Docs

- Repo-local `scanbook` skill + `.pi/settings.json` 스킬 로딩 (이전 스냅샷부터 누적).
- MinerU를 scan→EPUB primary로 정렬, vision/Opus 전사·marker/surya OCR은 retired/fallback로 표기.
- README/AGENTS/BACKENDS에 syndicate 백엔드·스킬 동기화.

## v2026.6.2

First CalVer snapshot. memex-kb is a mixed document-workflow toolkit
(ingestion, conversion, proposal authoring, publishing templates).

### Features

- **MinerU → org → EPUB pipeline**: `scripts/mineru2org.py` post-processes
  MinerU VLM markdown into clean Org — heading-hierarchy reconstruction,
  footnote ref/definition linking (from `content_list.json`), image and
  LaTeX-equation links, HTML-residue cleanup (`<details>`/`<table>`/mermaid).
  Book config under `scripts/corrections/*.json` drives corrections, structure,
  and EPUB metadata. Validated end-to-end (epubcheck 0 errors).
- **MinerU VLM client**: reproducible thin client (`mineru-client/`, `run.sh
  mineru-setup`/`mineru-parse`) talking to a remote vLLM MinerU server.
- **diff-review QA**: engine-agnostic conflict extractor (`scripts/diff_review.py`,
  `run.sh diff-review`) for comparing two transcriptions.
- **scanpdf2org**: scanned PDF → page render → vision transcription → Org.
- **org → EPUB**: `run.sh org2epub-build` thin wrapper over the local ox-epub fork.
- **Proposal pipeline**: Google Docs → Markdown → Org → ODT/DOC deliverables.
- **Publishing templates**: Org→ACM paper PDF, Quarto/Reveal.js slides,
  Org→PPTX injection (`org2pptx`).
- **Backends**: Google Docs export, Threads archive, Confluence cleanup,
  GitHub Stars → BibTeX, Naver Blog crawler.

### Changed

- Retired the marker (surya OCR) engine — MinerU VLM wins on speed and accuracy.
  `diff_review.py` preserved into `scripts/`; `run.sh` rewired to `diff-review`.
- EPUB export delegates fully to the ox-epub fork (no in-repo post-processing stack).
