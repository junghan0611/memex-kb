# mineru-client (로컬 MinerU 4.x)

MinerU **4.5.6** 을 이 노트북 CPU 로 돌린다. 글자·수식은 VLM(`MinerU2.5-Pro-2605-1.2B` GGUF,
llama.cpp)이, 레이아웃은 소형 ONNX 모델이 맡는다. torch/CUDA/vLLM 불필요.
용량: venv ~730M + 모델 ~1.4G(`~/.mineru`, 첫 실행 때 다운로드).

실측(cyborg, 2026-12-29): 본문 7쪽 417초, 즉 **쪽당 약 1분**. 한 권은 몇 시간이므로 tmux 에서 돌린다.
gpu2i vLLM 서버는 더 쓰지 않는다(2026-12-29 결정).

## 설치 — 한 방

```bash
./run.sh mineru-setup
```

`uv sync` 한 번이면 끝. opencv 는 `pyproject.toml` 의 `[tool.uv] override-dependencies`
로 full opencv-python 을 막고 **headless 만** 설치하게 고정돼 있다(헤드리스 NixOS 에서
full opencv 는 libxcb 부재로 크래시). 별도 교체 단계 불필요.

## 사용 — run.sh 권장 (env 우회 내장)

```bash
./run.sh mineru-parse <INPUT.pdf|DIR> [OUTPUT_DIR]
# 예: ./run.sh mineru-parse scanpdf/<book>001.pdf mineru-client/out --pages 1-20
```

실체는 `scripts/mineru_parse.py` 다. 4.x CLI 가 `-b vlm-http-client` 와 `content_list.json` 파일 출력을
없애서, 공개 Python API 로 파싱하고 아래 산출물 배치를 유지한다.
**한글은 VLM 만 읽는다** — `basic` 등급과 `txt` 모드는 한글이 전멸하므로 쓰지 않는다.

## 외부 VLM 서버 (선택)

OpenAI 호환 서버에 같은 모델이 떠 있으면 `MINERU_SERVER_URL=http://host:port ./run.sh mineru-parse …`.

## 산출물

```
out/<doc>/vlm/<doc>.md                 # Markdown (수식 $...$ LaTeX, 그림 ![](images/..))
out/<doc>/vlm/images/*.jpg             # 추출된 그림
out/<doc>/vlm/<doc>_content_list.json  # 구조 JSON
out/<doc>/vlm/<doc>_middle.json        # 재렌더 가능한 중간 표현
```

## 품질 가드

MinerU VLM도 가끔 오독(탈자, 장식헤더)이 있다. `./run.sh diff-review` 는
엔진 무관이라 MinerU md ↔ 기준본 대조 QA 에 그대로 쓴다.
