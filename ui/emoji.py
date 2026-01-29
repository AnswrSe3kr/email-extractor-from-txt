"""
😀 Emoji Registry — fonte única de emojis.
Emojis SEMPRE ativos. Proíbe emojis hardcoded no código.
Autoria: AnswrSe3kr
"""


class EmojiRegistry:
    """Registry central de emojis. Usar E.get('key') ou E.fmt('key', 'texto')."""

    _MAP = {
        # Status
        "ok": "✅",
        "fail": "❌",
        "warn": "⚠️",
        "info": "ℹ️",
        # Fluxo
        "start": "🚀",
        "extract": "📧",
        "validate": "🧪",
        "domains": "🌐",
        "analysis": "🧠",
        "report": "📊",
        # Arquivos
        "file": "📄",
        "folder": "📁",
        "log": "📋",
        "custody": "🔐",
        "hash": "🔐",
        "size": "📦",
        "encoding": "🔤",
        # Ranking
        "gold": "🥇",
        "silver": "🥈",
        "bronze": "🥉",
        # Outros
        "stats": "📊",
        "list": "📋",
        "progress": "⏳",
    }

    @classmethod
    def get(cls, key: str) -> str:
        """Retorna emoji para a chave. Fallback: ''."""
        return cls._MAP.get(key, "")

    @classmethod
    def fmt(cls, key: str, text: str) -> str:
        """Retorna emoji + espaço + texto."""
        return f"{cls.get(key)} {text}"


# Instância global para uso: E.get("ok"), E.fmt("file", "Arquivo")
E = EmojiRegistry
