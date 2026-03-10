import argparse
import time
from pathlib import Path

from .splitter import split_pdf


def main():
    parser = argparse.ArgumentParser(
        prog="split-happens",
        description="Split Happens - CLI tool to split PDF files into individual pages"
    )
    parser.add_argument("files", nargs="+", type=Path, help="PDF files to split")
    args = parser.parse_args()

    start_time = time.time()
    results = []
    total_pages = 0

    for pdf_path in args.files:
        if not pdf_path.exists():
            print(f"Error processing {pdf_path.name}: File not found: {pdf_path}")
            results.append({
                "filename": pdf_path.name,
                "pages": 0,
                "error": "File not found"
            })
            continue

        if pdf_path.suffix.lower() != ".pdf":
            print(f"Error processing {pdf_path.name}: Not a PDF file: {pdf_path}")
            results.append({
                "filename": pdf_path.name,
                "pages": 0,
                "error": "Not a PDF file"
            })
            continue

        result = split_pdf(pdf_path)
        if result.error:
            print(f"Error processing {pdf_path.name}: {result.error}")
            results.append({
                "filename": pdf_path.name,
                "pages": 0,
                "error": result.error
            })
        else:
            print(f"✓ {pdf_path.name}: {result.pages_extracted} pages extracted")
            results.append({
                "filename": pdf_path.name,
                "pages": result.pages_extracted,
                "error": None
            })
            total_pages += result.pages_extracted

    elapsed = time.time() - start_time

    print("\n" + "=" * 40)
    print("REPORT")
    print("=" * 40)
    print(f"Processed files: {len([r for r in results if not r['error'] or r['error'] in ['File not found', 'Not a PDF file']])}")
    print(f"Total pages extracted: {total_pages}")

    errors = [r for r in results if r["error"]]
    if errors:
        print(f"Errors ({len(errors)}):")
        for err in errors:
            print(f"- {err['filename']}: {err['error']}")

    print(f"Total time: {elapsed:.2f}s")
