import pytest
from pathlib import Path
from pdf_splitter.splitter import SplitResult, split_pdf


class TestSplitResult:
    def test_split_result_structure(self):
        result = SplitResult(
            original_path=Path("test.pdf"),
            pages_extracted=5,
            output_files=[Path("test_01.pdf"), Path("test_02.pdf")],
            error=None
        )

        assert result.original_path == Path("test.pdf")
        assert result.pages_extracted == 5
        assert len(result.output_files) == 2
        assert result.error is None


class TestSplitPdf:
    def test_split_nonexistent_file(self, tmp_path):
        nonexistent = tmp_path / "nonexistent.pdf"
        result = split_pdf(nonexistent)

        assert result.original_path == nonexistent
        assert result.pages_extracted == 0
        assert result.output_files == []
        assert result.error is not None
        assert "Failed to read PDF" in result.error

    def test_split_invalid_pdf(self, tmp_path):
        invalid_pdf = tmp_path / "invalid.pdf"
        invalid_pdf.write_text("This is not a PDF file")

        result = split_pdf(invalid_pdf)

        assert result.original_path == invalid_pdf
        assert result.pages_extracted == 0
        assert result.output_files == []
        assert result.error is not None
        assert "Failed to read PDF" in result.error
