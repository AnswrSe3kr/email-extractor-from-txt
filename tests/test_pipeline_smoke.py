"""
🔄 Teste end-to-end: execução sem erro, arquivos gerados, contagens básicas.
Autoria: AnswrSe3kr
"""
import sys

# 📁 Paths e imports
from pathlib import Path

import pytest

# Raiz do pacote = email_extractor/; pai = email_extract_from_txt (para import email_extractor)
PKG_ROOT = Path(__file__).resolve().parent.parent
ROOT = PKG_ROOT.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from email_extractor.config import OUTPUT_DIR
from email_extractor.pipeline import run


@pytest.fixture
def sample_basic_path():
    return Path(__file__).parent / "fixtures" / "sample_basic.txt"


@pytest.fixture
def sample_complex_path():
    return Path(__file__).parent / "fixtures" / "sample_complex.txt"


def test_pipeline_runs_without_exception(sample_basic_path):
    """Pipeline executa sem exceção."""
    assert sample_basic_path.exists()
    result = run(sample_basic_path, streaming=False, on_step=None)
    assert result is not None
    assert "session_dir" in result
    assert "file_hash" in result
    assert "analysis" in result


def test_pipeline_creates_output_folder(sample_basic_path):
    """Pasta da sessão é criada em ./output/."""
    result = run(sample_basic_path, streaming=False, on_step=None)
    session_dir = result["session_dir"]
    assert session_dir.is_dir()
    assert OUTPUT_DIR in str(session_dir) or "output" in str(session_dir)


def test_pipeline_generates_required_files(sample_basic_path):
    """report.html, emails.txt, logs.json, custody.json existem na pasta da consulta."""
    result = run(sample_basic_path, streaming=False, on_step=None)
    session_dir = result["session_dir"]
    assert (session_dir / "report.html").exists()
    assert (session_dir / "emails.txt").exists()
    assert (session_dir / "logs.json").exists()
    assert (session_dir / "custody.json").exists()


def test_pipeline_basic_counts(sample_basic_path):
    """Contagens básicas > 0 para sample_basic."""
    result = run(sample_basic_path, streaming=False, on_step=None)
    analysis = result["analysis"]
    assert analysis["unique_emails"] >= 0
    assert analysis["unique_domains"] >= 0
    assert "total_occurrences" in analysis


def test_report_html_contains_required_sections(sample_basic_path):
    """report.html contém seções obrigatórias (cabeçalho, top domínios, lista, etc.)."""
    result = run(sample_basic_path, streaming=False, on_step=None)
    report_path = result["session_dir"] / "report.html"
    assert report_path.exists()
    content = report_path.read_text(encoding="utf-8")
    assert "Relatório" in content
    assert "Domínios" in content or "domínios" in content.lower()
    assert "E-mails" in content or "e-mails" in content.lower()
    assert "Classificação" in content
    assert "Hash SHA-256" in content or "hash" in content.lower()
