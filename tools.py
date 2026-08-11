import json
from pathlib import Path

from agno.tools import tool


@tool
def ler_transcricoes(creator: str) -> str:
    """Lê as transcrições de vídeos de um creator e retorna todas em uma única string em markdown.

    Args:
        creator: Nome do creator, igual ao nome do arquivo <creator>.json (ex: "kallaway").
    """
    path = Path(f"{creator}.json")
    if not path.exists():
        return f"Nenhuma transcrição encontrada para '{creator}'."

    transcriptions = json.loads(path.read_text(encoding="utf-8"))

    blocks = [
        f"Transcript {i}\n{text.strip()}"
        for i, text in enumerate(transcriptions.values(), start=1)
    ]

    return "\n\n".join(blocks)
