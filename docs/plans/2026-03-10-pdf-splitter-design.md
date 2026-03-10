# Split Happens - Design

> Created: 2026-03-10

## Goal
CLI tool that receives one or more PDF files as arguments and generates a separate PDF file for each page of the original document.

## Requirements

### Input
- One or more PDF files passed as command line arguments
- Example: `split-happens file1.pdf file2.pdf`

### Output
- Location: Same folder as original file
- Naming format: `{name}_{number:02d}.pdf` (e.g., `document_01.pdf`, `document_02.pdf`)

### Error Handling
- For each problematic file: display error in console and continue with others
- At the end: display a summary report

### Report (English)
- Number of processed files
- Total pages extracted
- List of errors (if any)
- Total execution time

### Compatibility
- macOS, Linux, Windows (cross-platform)
- Python 3.8+

## Architecture

```
split-happens/
├── pyproject.toml           # Project config + dependencies
├── src/pdf_splitter/
│   ├── __init__.py
│   ├── cli.py               # CLI interface (argparse)
│   └── splitter.py          # Core logic (pypdf)
└── tests/
    └── test_splitter.py     # Unit tests
```

## Dependencies
- pypdf >= 3.0.0 (PDF manipulation)
- Python standard library: argparse, pathlib, time

## Usage

```bash
# Install
pip install -e .

# Run
split-happens document.pdf
split-happens doc1.pdf doc2.pdf doc3.pdf

# Output in same folder:
# document_01.pdf
# document_02.pdf
# ...
```
