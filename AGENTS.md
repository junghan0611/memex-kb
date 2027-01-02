# AGENTS

This file explains how coding agents should work inside the `memex-kb` repository.

It is written for maintainers, local coding agents, and any automation that needs to inspect, edit, or extend the repo safely.

---

## 1. Repository snapshot

`memex-kb` is no longer just a knowledge-base converter.
It is now a mixed toolkit for:

- document ingestion from external systems
- format conversion into Markdown / Org / BibTeX / ODT / DOC / PDF
- proposal-authoring pipelines
- reusable publishing templates for papers and presentations

### Current high-value areas

- **Google Docs export** with tab-aware Markdown extraction
- **Threads export** into a single Org archive with images and replies
- **Confluence export cleanup** for AI-friendly Markdown
- **GitHub Stars → BibTeX** export
- **Naver Blog crawling** into Denote-style outputs
- **Anthropic HTML paper → Org** for Distill (`transformer-circuits.pub`) papers, math/figure/citation-aware, round-trippable to HTML
- **Proposal pipeline** for Google Docs → Markdown → Org → ODT/DOC workflows
- **Template workflows**:
  - Org → ACM paper PDF (`templates/arxiv-acm/`)
  - Quarto presentation template (`templates/presentation/`)
  - Org → branded PPTX injection (`templates/presentation-pptx/`)

---

## 2. Working rules

### Always use the Nix environment for Python-based work

Preferred:

```bash
nix develop --command python scripts/threads_exporter.py --download-images
```

Also acceptable after `direnv allow`:

```bash
python scripts/threads_exporter.py --download-images
```

Avoid running Python scripts outside the flake environment unless the task is explicitly trivial and dependency-free.

### Use `run.sh` first when a command already exists

`./run.sh` is the main human/agent entry point.
Before adding a new script path to documentation, check whether the same workflow already has a `run.sh` command.

### Do not commit unless explicitly asked

When updating docs or code:

- make the edits
- show the diff / summary
- stop before commit unless the user asks for commit and/or push

### Keep documentation synchronized

If you add or change a backend, pipeline, or template, update the relevant docs in the same task:

- `README.md`
- `AGENTS.md`
- `BACKENDS.md` if backend-related
- `run.sh` if it should be a public command

---

## 3. Repo map for agents

```text
memex-kb/
├── README.md
├── AGENTS.md
├── BACKENDS.md
├── DEVELOPMENT.md
├── DENOTE-RULES.md
├── run.sh
├── flake.nix
├── config/
├── scripts/
├── templates/
│   ├── arxiv-acm/
│   ├── presentation/
│   └── presentation-pptx/
├── proposal-pipeline/
├── scanpdf2org/
├── epub2org/
├── orgadoc2odt/
├── office/
├── docs/
└── logs/
```

### Directory guidance

#### `scripts/`
Primary location for backend integrations and small conversion tools.
Important files include:

- `gdocs_md_processor.py`
- `threads_exporter.py`
- `refresh_threads_token.py`
- `confluence_to_markdown.py`
- `gh_starred_to_bib.sh`
- `md_to_gdocs.py`
- `md_to_gdocs_html.py`
- `naver_blog_crawler.py`
- `syndicate.py` — ROSSE 배포 묶음 생성기 (이슈 #4). **`.claude/skills/syndicate/` 먼저 읽기.**
- `anthropic_paper_to_org.py` — Anthropic Distill HTML 논문 → Org (수식/그림/인용/각주 보존). **`.claude/skills/anthropic-paper2org/` 먼저 읽기.**

#### `templates/`
Reusable publishing starters.

- `arxiv-acm/` — Org → ACM paper workflow
- `presentation/` — Quarto / Reveal.js presentation template
- `presentation-pptx/` — Org → PPTX template injection using `python-pptx`

#### `proposal-pipeline/`
The most end-to-end workflow in the repository.
Used for proposal documents that move through:

Google Docs → Markdown → Org-mode → ODT → DOC/HWP-oriented deliverables

#### Scan-to-EPUB pipeline — **see the `scanbook` skill**

Primary path: **MinerU 4.x (local CPU) → `scripts/mineru2org.py` → Org → ox-epub**.
The full operating procedure (local MinerU parsing, per-book config authoring,
correction strategy, gotchas, new-book checklist) lives in the repo-local skill
**`.claude/skills/scanbook/SKILL.md`** — read it before any scanbook work. run.sh alone
does not cover the correction judgment.

- **MinerU** is the primary transcription engine. Vision/Opus full transcription is **retired**
  (kept only as a gold oracle for books that already have a `scanpdf/work/<book>/org/` vision draft).
  The marker (surya OCR) engine is removed; `scripts/diff_review.py` (`./run.sh diff-review`) is
  the engine-agnostic QA tool that survived it.
- `scanpdf2org/` — older scanned PDF → page render → vision transcription surface (`README.org`).
- `~/repos/gh/ox-epub` — maintained local fork for Org → **clean EPUB 3.0** (EPUB3 native + headless).
  memex-kb must not reintroduce an internal `epub_upgrade.py` / `org2epub.el` post-processing stack.
- `./run.sh org2epub-build <book.org>` is a thin wrapper that loads the ox-epub fork directly
  and runs `epubcheck`.
- Book data + outputs live in the nested private repo `scanpdf/` (Forgejo `glg-bot/scanpdf`).

Together: scanned PDF → Org → EPUB. `epub2org/` is the reverse (EPUB → Org, conventions in `PATTERNS.org`).

#### Source-independent Org rendering — **see the `org-rendering` skill**

For a book or long-form document entering Org from **PDF, EPUB, or HTML**, read
`.claude/skills/org-rendering/SKILL.md` after extraction and before flattening
text.  It defines the shared output contract: classify structure first; reflow
only ordinary prose; preserve and validate footnotes, bibliography, index,
figures, columns, and uncertain material.  `scanbook` remains the OCR/acquisition
procedure; `org-rendering` is the source-independent Org rendering procedure.

#### Book translation (booktrans) — **read the repo-local `booktrans` skill first**

The operating SSOT is `.claude/skills/booktrans/SKILL.md`; it begins with `PHILOSOPHY.md`
"두 번째 기둥" and then hands runtime procedure to upstream's `SKILL.md`. Do not invoke upstream
directly while skipping this front door — it carries GLG's voice, surface-form, audiobook
acceptance, scope-stop, and vocabulary-handoff rules.

Foreign-language works → Korean the maintainer can actually read, translated by his own agents
against his own glossary. This is the last link in the same chain as `scanbook` / `paper2org` /
`epub2org`: making unreadable things readable.

The stance is not decoration — it decides quality calls. **Term consistency outranks sentence
polish**, the author's voice must not be flattened into smooth Korean, and the pass/fail test is
listening to a real chapter, not `epubcheck`. Source stays beside the translation so the original
is always reachable. Legally obtained sources, personal reading only, never distributed —
same copyright rule as `scanpdf/`.

Implementation is **upstream-first**: use `~/repos/3rd/translate-book` (`deusyu/translate-book`)
unmodified at pin `5d07e73`, artifacts under its `tests/.artifacts/` only. Do **not** rebuild a
vendor/capture/inventory framework inside memex-kb — that was tried and discarded on 2026-08-10
(10,312 lines, commit `a2edcbc`; reverting the assumption that upstream is a library rather than a
finished application). Translated bodies are copyright derivatives and never land in this PUBLIC
repo. For the first usable path, upstream's v2 glossary/meta interface remains the translation
working surface; chapter/book barriers leave a small machine-readable vocabulary handoff for the
dictcli/andenken owners. Their tuple/ontology design and an optional Org output stage are separate
follow-ups and must not delay a listenable EPUB. Live work axis: **issue #6** (RAIL, measured
figures, recovery trigger, prohibitions).

When a source EPUB marks notes with bare symbols, or a translated section should also be harvested
into Org, use `./run.sh booktrans-bridge` (`scripts/booktrans_bridge.py`): `align` pairs each note
marker with the link the original EPUB has on it, `extract` writes the source notes for a small
translation assignment, `inject` puts the translated notes into the translated chunks as real
footnotes, and `org` converts a range of translated chunks into one Org file. It writes only beside
upstream's chunks. The reading EPUB still comes from the pandoc recipe in the skill; a refined Org →
EPUB edition is a separate task.

#### `orgadoc2odt/`
Org + AsciiDoc merged-cell tables → ODT. This is the entry point for Korean HWP deliverables:
**Org → ODT → DOC → open in 한글 → save as HWP**.

Direct HWPX/OWPML XML manipulation was retired on 2026-07-28 (`hwpx2org/`,
`orgadoc2odt/_legacy/`, and the `python-hwpx` flake derivation are gone). Do not reintroduce it —
patching template XML to preserve formatting cost more than it returned. Note that
`proposal-pipeline` still parses the `:HWPX_IDX:` Org property; that is a plain text attribute
and has no dependency on the removed library.

#### `office/`
Contains real-world working artifacts and examples.
Treat this as practical context, not as a general-purpose public API.

---

## 4. Main commands agents should know

Use `./run.sh` when possible.

### Google Docs

```bash
./run.sh gdocs-export <DOC_ID>
./run.sh gdocs-export-kiat
./run.sh gdocs-wrapper <DOC_ID>
```

### Threads

```bash
./run.sh threads-export --download-images
./run.sh threads-token-exchange <SHORT_TOKEN>
./run.sh threads-token-test
./run.sh threads-token-refresh
```

### GitHub Stars

```bash
./run.sh github-starred-export
```

### Confluence

```bash
./run.sh confluence-convert <INPUT.doc> [OUTPUT.md]
./run.sh confluence-batch <INPUT_DIR> [OUTPUT_DIR]
```

### Proposal pipeline

```bash
./run.sh proposal-build
./run.sh proposal-convert <INPUT.md>
./run.sh proposal-merge
./run.sh proposal-odt-fix <INPUT.odt>
./run.sh proposal-export-odt [ORG_FILE]
```

### Naver Blog

```bash
./run.sh naver-list <BLOG_ID>
./run.sh naver-get <BLOG_ID> <LOG_NO>
./run.sh naver-crawl <BLOG_ID> [--refresh-list] [--skip-images]
./run.sh naver-verify
./run.sh naver-retry <BLOG_ID>
./run.sh naver-wordmap
```

**memex-kb owns the crawler; the archive repo owns the archive.** The largest consumer is
`~/repos/gh/naver-saiculture` (private — 이기상 교수 블로그, 3,400+ org). Collecting and
tidying that archive is **that repo's job**, not this one: its `AGENTS.md` and the repo-local
skill `.claude/skills/saiculture/` are the SSOT for procedure, copyright rules, and gotchas.
Fix parser bugs here; run collection there.

Two crawler facts worth carrying (both fixed 2026-08-13, learned the hard way):

- Resume matches on the **`#+source:` log_no index**, never on filename — Denote filenames
  carry no log_no, so the old `glob("*<log_no>*")` check never matched and silently
  re-downloaded everything. `--refresh-list` is required to see new posts at all;
  without it the cached `posts.json` wins.
- Pre-2015 posts serve no body on the mobile page. `fetch_legacy_body()` falls back to
  desktop `PostView.naver` (`post-view<logNo>` container). Without it those posts save as
  header-only shells.

### ROSSE 배포 (syndicate) — **see the `syndicate` skill**

가든 canonical 노트 → 매체별 복붙 묶음 1파일. 면별 포맷 규칙·복붙 함정·워크플로는
repo-local 스킬 `.claude/skills/syndicate/SKILL.md`가 SSOT (run.sh는 명령만 덮는다).
전략 SSOT는 autholog 노트 `20250324T110312`. 이슈 #4.

```bash
./run.sh syndicate <INPUT.md>           # → out/syndicate/<name>.bundle.md
./run.sh syndicate-specs                 # 매체 포맷 명세 표
```

### Anthropic HTML 논문 → Org (paper2org) — **see the `anthropic-paper2org` skill**

Anthropic Distill(`transformer-circuits.pub`) HTML 공개논문 → Org. **범용 HTML 아님**(Distill `<d-article>` 전용).
수식은 `<d-math>` LaTeX 소스 무손실, 인용 org-cite, 각주 보존, 그림은 정적 PNG 임베드 + JS 인터랙티브는
캡션+라이브링크 대체. org→HTML 왕복으로 "논문 쓰기 포맷=org" 실증. 산출물은 `out/anthropic-paper/`(gitignore,
원문 저작권=Anthropic). 판단·함정은 `.claude/skills/anthropic-paper2org/SKILL.md`가 SSOT.

org(SSOT) → **다중 export**: **PDF**(`paper2org-pdf`, `--acmart` 브리지가 저자 N명→acmart 프리앰블,
`[cite:@k]`→natbib `\cite{}` 로 바꿔 `templates/arxiv-acm`+`scripts/paper_build.el`, texlive nix-shell)와
**web HTML**(`paper2org-html`, **pandoc --citeproc**=org-cite 파싱→(Author Year)+참고문헌, emacs·texlive 불필요).
J-space 검증: PDF 93쪽·인용 155개 bibtex 해석 / HTML raw `[cite:` 0·csl-entry 173·citation span 정상·MathJax.
docx=pandoc 은 후속 — NEXT 참조.

**인터랙티브 캡슐**(`paper2org-capsule`, `scripts/paper_capsule_sweep.mjs`): 텍스트 보존을 넘어 논문의
**웹문서 생명성**을 회수. headless Chrome **CDP 직접**(Playwright 없음, npm 의존 0 = flake nodejs +
호스트 google-chrome-stable)으로 load+scroll 네트워크 스윕 → 런타임이 fetch 하는 bundle.js·parquet·json·css
자산을 same-origin 서버경로 그대로 `capsule/`에 미러 + `capsule-manifest.json`(sha256). 기본 `--serve-check`가
docroot 재스윕으로 **외부요청 0 단언**(오프라인 완전성). jspace: 219 파일 11.3MB, 재스윕 PASS. 2층 런타임
= `/anthropic-serve/`(distill+katex, 범용) + `/2026/workspace/`(bundle.js=논문 전용). 캡슐 산출물=`out/`(gitignore, 원문 저작권=Anthropic).

**org→인터랙티브 HTML**(`paper2org-interactive`, `anthropic_paper_to_org.py --interactive`): GLG 명제 실증 —
**org=SSOT, LaTeX/Typst/Quarto 없이 pandoc 만으로 인터랙티브 문서 생성.** 인터랙티브 figure 를 원본 `<figure
data-fignum>` outerHTML verbatim 으로 `#+begin_export html` 블록에 보존(수식/인용보다 먼저 protect → figcaption
custom element pristine), 원문 head 런타임을 `#+HTML_HEAD_EXTRA`, `<d-article>`/`<d-contents>` 래퍼도 org raw 블록
(=pandoc template 파일 0). pandoc `--katex=/anthropic-serve/katex/`(로컬, 외부요청 0). 산출물 = 캡슐 트리 안
`capsule/<url-path>/<name>.interactive.html`, docroot=capsule 로 열면 bundle.js 가 figure hydrate. jspace 실증:
figure 84, 외부요청 0, parquet 39 로컬 fetch, 콘솔 에러 0. SSOT=interactive.org+manifest. prose 컬럼 폭 폴리시=NEXT.

```bash
./run.sh paper2org <URL> [--name NAME] [--fetch]        # → <outdir>/<name>/<name>.org
./run.sh paper2org-pdf <URL> [--name NAME] [--outdir DIR]   # → <name>.acmart.pdf (ArXiv급)
./run.sh paper2org-html <URL> [--name NAME] [--outdir DIR]  # → <name>.html (인용/수식 렌더)
./run.sh paper2org-capsule <URL> [--name NAME] [--no-verify] # → <name>/capsule/ (오프라인 hydrate 캡슐)
./run.sh paper2org-interactive <URL> [--name NAME]      # → capsule/<url-path>/<name>.interactive.html (org→인터랙티브)
# 예: ./run.sh paper2org-pdf https://transformer-circuits.pub/2026/workspace/index.html --name jspace
```

### Other conversion helpers

```bash
./run.sh md-to-gdocs <INPUT.md>
./run.sh md-to-gdocs-html <INPUT.md>
./run.sh arxiv-build [ORG_FILE]
```

### Utility

```bash
./run.sh env-check
./run.sh secret-scan
./run.sh categorize-test
./run.sh denote-test
```

---

## 5. Current documentation state

When you update docs, reflect the repository as it exists now, not as it existed during the original Google Docs-only phase.

Important current realities:

1. The repository includes **multiple pipelines**, not only backends.
2. `templates/presentation-pptx/` is now a first-class template area.
3. `templates/arxiv-acm/` is also a first-class template area.
4. `proposal-pipeline/`, `orgadoc2odt/`, and `office/` are part of the meaningful repo surface.
5. `README.md` should describe the repository as a **document workflow toolkit**, not just a KB converter.

---

## 6. Validation guidance

There is no single formal test suite yet.
Use targeted validation based on what you changed.

### Safe checks

```bash
./run.sh env-check
./run.sh secret-scan
nix develop --command python scripts/refresh_threads_token.py --test
nix develop --command python scripts/denote_namer.py
nix develop --command python scripts/categorizer.py
```

### For documentation-only changes

Usually enough:

- verify file paths exist
- verify command names match `run.sh`
- verify links in README / AGENTS are correct
- run `git diff --stat`

---

## 7. Known pitfalls

### 7.1 Nix first

If a Python script depends on packages from `flake.nix`, do not assume the global Python environment is correct.

### 7.2 `run.sh` is the public interface

If a workflow already exists in `run.sh`, document that first.
Only document raw script invocation when it adds useful detail.

### 7.3 Denote timestamp uses capital `T`

Correct:

```text
20250913T150000
```

Incorrect:

```text
20250913t150000
```

### 7.4 Org-mode export requires careful escaping

For Org output, special characters like `*`, `[`, `]`, `_`, `~`, and `=` can break rendering if not escaped correctly.

### 7.5 Google Docs export is tab-aware

Prefer `gdocs_md_processor.py export` and the corresponding `run.sh gdocs-export` workflow instead of older ad-hoc paths.

### 7.6 PPTX template injection is not the same as HTML slide generation

- `templates/presentation/` → Quarto / Reveal.js HTML slides
- `templates/presentation-pptx/` → inject Org content into an existing PowerPoint template

Do not confuse these two in docs or implementation notes.

### 7.7 `pandoc --reference-doc` is not enough for localized PPTX templates

The repo now contains `org2pptx` specifically because layout-name-based approaches fail on many real-world templates with non-English layout names.

---

## 8. If you add or change a backend/template

Update all relevant surfaces before finishing:

### Backend changes

- implementation in `scripts/` or another relevant directory
- command exposure in `run.sh`
- `BACKENDS.md`
- `README.md`
- `AGENTS.md`

### Template changes

- template directory under `templates/`
- local `README.md` inside that template directory
- root `README.md`
- `AGENTS.md`
- `run.sh` if a convenient command should exist

---

## 9. Style expectations

### Python

- follow existing script style
- prefer type hints where practical
- use logging for non-trivial scripts
- keep conversion logic explicit and inspectable

### Bash

- keep `set -e`-style safety
- use readable command wrappers
- prefer clear usage/help comments inside `run.sh`

### Documentation

- write clear English when updating shared project docs
- prefer accurate, current descriptions over aspirational ones
- avoid stale paths and outdated architecture summaries

---

## 10. Important files to read before larger edits

- `README.md`
- `PHILOSOPHY.md` — why this repo exists. Read the booktrans section before any translation work.
- `BACKENDS.md`
- `DEVELOPMENT.md`
- `DENOTE-RULES.md`
- `proposal-pipeline/README.md`
- template-local READMEs under `templates/`

---

## 11. Contact

- Developer: **Junghan Kim** (`junghanacs`)
- GitHub: <https://github.com/junghan0611>
- Blog: <https://notes.junghanacs.com>
