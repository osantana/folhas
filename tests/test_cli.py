import pytest
from pypdf import PdfReader

from folhas.cli import main

A4_SHORT = 595.28
A4_LONG = 841.89


def page_size(page):
    return (pytest.approx(float(page.mediabox.width), abs=0.01), pytest.approx(float(page.mediabox.height), abs=0.01))


def test_grid_writes_a4_page(tmp_path):
    output = tmp_path / "grid.pdf"

    main(["grid", str(output)])

    pages = PdfReader(output).pages
    assert len(pages) == 1
    assert page_size(pages[0]) == (A4_SHORT, A4_LONG)


def test_missing_command_exits_2():
    with pytest.raises(SystemExit) as failure:
        main([])

    assert failure.value.code == 2


def test_sheet_writes_a4_landscape_page(tmp_path):
    output = tmp_path / "sheet.pdf"

    main(["sheet", str(output)])

    pages = PdfReader(output).pages
    assert len(pages) == 1
    assert page_size(pages[0]) == (A4_LONG, A4_SHORT)


def test_sheet_draws_title_and_student_fields(tmp_path, monkeypatch):
    monkeypatch.setenv("FOLHAS_NAME", "Maria Silva")
    monkeypatch.setenv("FOLHAS_COURSE", "Arquitetura")
    monkeypatch.setenv("FOLHAS_STUDENT_ID", "123456")
    monkeypatch.setenv("LANGUAGE", "pt_BR")
    monkeypatch.chdir(tmp_path)

    main(["sheet", "sheet.pdf", "--title", "Projeção", "--sheet", "1/3", "--scale", "1:2"])

    text = PdfReader(tmp_path / "sheet.pdf").pages[0].extract_text()
    assert "NOME: MARIA SILVA" in text
    assert "CURSO: ARQUITETURA" in text
    assert "RA: 123456" in text
    assert "TÍTULO: PROJEÇÃO" in text
    assert "FOLHA: 1/3" in text
    assert "ESCALA: 1:2" in text


def test_sheet_labels_default_to_english(tmp_path, monkeypatch):
    monkeypatch.setenv("LANGUAGE", "en")
    output = tmp_path / "sheet.pdf"

    main(["sheet", str(output)])

    text = PdfReader(output).pages[0].extract_text()
    assert "NAME:" in text
    assert "STUDENT ID:" in text
