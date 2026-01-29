"""
⚙️ Configuração central do projeto.
Centraliza constantes globais: versão, diretório de saída, limites e padrões.
Autoria: AnswrSe3kr
"""
import os

# 📌 Identificação
VERSION = "1.0.0"
AUTHOR = "AnswrSe3kr"
APP_NAME = "Email Extractor from TXT"

# 📁 Diretório de saída (relativo ao CWD)
OUTPUT_DIR = os.path.join(os.getcwd(), "output")

# 📏 Limites
MAX_FILENAME_LENGTH = 100
MAX_TLD_LENGTH = 24

# 📋 Padrões
SUPPORTED_EXTENSION = ".txt"
