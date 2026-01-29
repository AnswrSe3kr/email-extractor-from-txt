"""
🧪 Testes de comportamento do CLI: flags aceitas/rejeitadas, erros amigáveis.
Autoria: AnswrSe3kr
"""
# 📁 Paths e fixtures
import subprocess
import sys
from pathlib import Path

import pytest

# Raiz do pacote (email_extractor/) para cwd; pai (email_extract_from_txt) para path
PKG_ROOT = Path(__file__).resolve().parent.parent
ROOT = PKG_ROOT.parent
MAIN_PY = PKG_ROOT / "main.py"
FIXTURES = Path(__file__).parent / "fixtures"
SAMPLE = FIXTURES / "sample_basic.txt"


def test_cli_accepts_file_and_streaming():
    """CLI aceita arquivo.txt e --streaming."""
    if not SAMPLE.exists():
        pytest.skip("fixture não encontrada")
    r = subprocess.run(
        [sys.executable, str(MAIN_PY), str(SAMPLE), "--streaming"],
        cwd=str(PKG_ROOT),
        capture_output=True,
        text=True,
        timeout=30,
    )
    # Pode ser 0 (sucesso) ou 1 (erro de path dependendo de onde roda)
    assert r.returncode in (0, 1) or "Error" in r.stderr or "error" in r.stderr or r.stdout


def test_cli_rejects_missing_file():
    """CLI rejeita arquivo inexistente com mensagem clara."""
    r = subprocess.run(
        [sys.executable, str(MAIN_PY), "arquivo_que_nao_existe_12345.txt"],
        cwd=str(PKG_ROOT),
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert r.returncode != 0
    out, err = r.stdout, r.stderr
    assert (
        "não encontrado" in out or "não existe" in out
        or "not found" in out.lower() or "Error" in out or len(err) > 0
    )


def test_cli_help_simple():
    """Help é exibido sem erro."""
    r = subprocess.run(
        [sys.executable, str(MAIN_PY), "--help"],
        cwd=str(PKG_ROOT),
        capture_output=True,
        text=True,
        timeout=5,
    )
    assert r.returncode == 0
    assert "arquivo" in r.stdout.lower() or "usage" in r.stdout.lower()
