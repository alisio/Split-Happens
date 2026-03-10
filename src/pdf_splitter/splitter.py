from dataclasses import dataclass, field
from pathlib import Path
from typing import List

from pypdf import PdfReader, PdfWriter


@dataclass
class SplitResult:
    original_path: Path
    pages_extracted: int
    output_files: List[Path]
    error: str | None = None


def split_pdf(pdf_path: Path) -> SplitResult:
    try:
        reader = PdfReader(pdf_path)
    except Exception as e:
        return SplitResult(
            original_path=pdf_path,
            pages_extracted=0,
            output_files=[],
            error=f"Failed to read PDF: {str(e)}"
        )

    output_files: List[Path] = []
    base_name = pdf_path.stem
    output_dir = pdf_path.parent

    try:
        for page_num, page in enumerate(reader.pages, start=1):
            writer = PdfWriter()
            writer.add_page(page)

            output_path = output_dir / f"{base_name}_{page_num:02d}.pdf"
            with open(output_path, "wb") as f:
                writer.write(f)

            output_files.append(output_path)

        return SplitResult(
            original_path=pdf_path,
            pages_extracted=len(output_files),
            output_files=output_files,
            error=None
        )
    except Exception as e:
        return SplitResult(
            original_path=pdf_path,
            pages_extracted=len(output_files),
            output_files=output_files,
            error=f"Failed to split PDF: {str(e)}"
        )
