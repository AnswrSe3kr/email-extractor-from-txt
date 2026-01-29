#!/usr/bin/env python3
"""
🚀 Ponto de entrada do projeto.
Configura path e chama cli.main(). Sem lógica de negócio.
Autoria: AnswrSe3kr
"""
import sys
from pathlib import Path

# 📁 Garantir que a raiz do projeto (pasta que contém email_extractor) esteja no path
_root = Path(__file__).resolve().parent.parent
if str(_root) not in sys.path:
    sys.path.insert(0, str(_root))

from email_extractor.cli import main  # noqa: E402

if __name__ == "__main__":
    main()
