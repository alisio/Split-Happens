# Split Happens

Command line tool to split PDF files into individual pages.

![Logo](./assets/logo.png){width=400px}

## Installation

```bash
pip install -e .
```

## Usage

```bash
split-happens file.pdf
split-happens doc1.pdf doc2.pdf doc3.pdf
```

## Output

Files are saved in the same folder as the original, with the format:
- `document_01.pdf`
- `document_02.pdf`
- `document_03.pdf`
- ...

## Report

At the end, a report is displayed with:
- Processed files
- Total pages extracted
- Errors found (if any)
- Total execution time

## Requirements

- Python 3.8+
- pypdf

## Development

``` dependencies
pip install -e ".[dev]"

#bash
# Install Run tests
pytest -v
```

## Author

Antonio Alisio de Meneses Cordeiro - alisio.meneses@gmail.com

## License

MIT License - see LICENSE file for details.

## Acknowledgments

This project was developed with generative AI assistance.
# Split-Happens
