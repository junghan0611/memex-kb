#!/usr/bin/env python3
"""MinerU 4.x 파싱 어댑터 — 3.x 시절 산출물 계약을 유지한다.

MinerU 4 CLI 는 `-b vlm-http-client` 를 없앴고 `content_list.json` 을 파일로 내주지 않는다.
후단(mineru2org.py, para-splits)은 그 파일을 읽으므로, 공개 Python API 로 파싱한 뒤
기존 배치 그대로 쓴다:

  <out>/<stem>/vlm/<stem>.md
  <out>/<stem>/vlm/<stem>_content_list.json
  <out>/<stem>/vlm/<stem>_middle.json
  <out>/<stem>/vlm/images/*.jpg

한글 주의 (4.5.6 실측): 소형 OCR(PP-OCRv6 ch)은 한글을 못 읽는다. 한글은 VLM 만 읽는다.
  - tier 는 standard/advanced 만 허용 (basic 은 한글 전멸)
  - ocr_mode 는 ocr 고정 (txt 는 본문을 VLM 에 보내지 않는다)

mineru-client/.venv 의 python 으로 실행한다: ./run.sh mineru-parse
"""

import argparse
import json
import sys
from io import BytesIO
from pathlib import Path

from mineru.config import VlmConfig
from mineru.parser import parse
from mineru.parser.base import ParseResult
from mineru.render import render_content_list
from PIL import Image

INPUT_SUFFIXES = {".pdf", ".png", ".jpg", ".jpeg", ".webp", ".tif", ".tiff", ".bmp"}


class MemoryWriter:
    """ParseResult.save() 가 요구하는 writer. 이름을 바꿔 쓰려고 메모리에 받는다."""

    def __init__(self) -> None:
        self.text: dict[str, str] = {}
        self.binary: dict[str, bytes] = {}

    def write_string(self, path: str, data: str) -> None:
        self.text[path] = data

    def write(self, path: str, data: bytes) -> None:
        self.binary[path] = data


def to_jpeg(data: bytes) -> bytes:
    """WebP crop → JPEG. 후단 EPUB 경로가 3.x 의 jpg 를 전제한다."""
    with Image.open(BytesIO(data)) as im:
        buf = BytesIO()
        im.convert("RGB").save(buf, "JPEG", quality=95)
        return buf.getvalue()


def save(result: ParseResult, stem: str, out_root: Path) -> Path:
    writer = MemoryWriter()
    result.save(writer)
    middle = writer.text["middle_json.json"]
    # 외부화된 이미지 경로를 가진 middle 에서 렌더해야 img_path 가 파일을 가리킨다.
    content_list = render_content_list(ParseResult.from_json(middle).middle_json)
    texts = {
        f"{stem}.md": writer.text["markdown.md"],
        f"{stem}_content_list.json": json.dumps(content_list, ensure_ascii=False, indent=4),
        f"{stem}_middle.json": middle,
    }

    dest = out_root / stem / "vlm"
    dest.mkdir(parents=True, exist_ok=True)
    for path, data in writer.binary.items():
        name = path
        if path.endswith(".webp"):
            name = path[: -len(".webp")] + ".jpg"
            data = to_jpeg(data)
            texts = {k: v.replace(path, name) for k, v in texts.items()}
        target = dest / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    for name, text in texts.items():
        (dest / name).write_text(text, encoding="utf-8")
    return dest


def main() -> int:
    ap = argparse.ArgumentParser(description="PDF/이미지 → Markdown + content_list + images (MinerU 4.x)")
    ap.add_argument("input", type=Path, help="PDF/이미지 파일 또는 디렉토리")
    ap.add_argument("output", type=Path, help="출력 루트")
    ap.add_argument("--server-url", default="", help="원격 VLM URL. 비우면 로컬 llama.cpp 추론(느림)")
    ap.add_argument("--tier", choices=["standard", "advanced"], default="standard")
    ap.add_argument("--pages", default="", help="1-based 범위 (예: 1-5,8)")
    args = ap.parse_args()

    if args.input.is_dir():
        inputs = sorted(p for p in args.input.iterdir() if p.suffix.lower() in INPUT_SUFFIXES)
    else:
        inputs = [args.input]
    missing = [p for p in inputs if not p.is_file()]
    if not inputs or missing:
        print(f"입력 없음: {missing or args.input}", file=sys.stderr)
        return 1

    failed = 0
    for path in inputs:
        try:
            result = parse(
                path,
                tier=args.tier,
                ocr_mode="ocr",
                page_range=args.pages,
                vlm_config=VlmConfig(server_url=args.server_url),
            )
            print(f"{path} → {save(result, path.stem, args.output)}")
        except Exception as exc:  # 배치에서 한 권이 실패해도 나머지는 계속한다
            failed += 1
            print(f"실패: {path}: {type(exc).__name__}: {exc}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
