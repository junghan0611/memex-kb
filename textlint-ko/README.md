# textlint-ko — 한글 textlint + kime

상태: 연결고리(textlint ↔ kime) 실증 완료(2026-06-04), 이후 휴면. 재개 여부는 GLG 가 정한다.

**무엇**: 한국어 글 린터를 memex-kb 안에서 self-contained 로 새로 짓는다. textlint(Node) + **kime(Kiwi 형태소)**.
형태소 분석이 해자 — regex만인 Vale 는 한국어 조사/어미 오탐에 익사한다(GLG 2023 `[[denote:20231108T061821]]`).
kime 가 품사를 줘서 "속도가"의 `가`(조사)·"거리이다"의 `이다`(계사)를 명사로 오인하지 않는다.

## 방향 고정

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

## 구현된 것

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

## 재개하면 할 일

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
