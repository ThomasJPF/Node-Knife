"""Varredura de diretorios para encontrar pastas node_modules."""

import os

from node_knife.display import Display
from node_knife.utils import calcular_tamanho_mb

DIRS_IGNORADOS = {
    '.git', '.hg', '.svn', '$RECYCLE.BIN',
    'System Volume Information', '.Trash',
}


def buscar_node_modules(
    diretorio_base: str,
    display: Display,
) -> list[tuple[str, float]]:
    """
    Busca recursivamente pastas node_modules.

    Retorna lista de tuplas (caminho, tamanho_mb) ordenada por tamanho desc.
    """
    display.print()
    display.warning("⏳ Escaneando diretórios...")
    display.info(f"📂 Base: {diretorio_base}\n")

    pastas = []

    try:
        for raiz, dirs, _ in os.walk(diretorio_base, topdown=True):
            dirs[:] = [
                d for d in dirs
                if not d.startswith('.') and d not in DIRS_IGNORADOS
            ]

            if 'node_modules' in dirs:
                caminho = os.path.join(raiz, 'node_modules')
                display.success(f"  ✓ Encontrado: {caminho}")
                tamanho = calcular_tamanho_mb(caminho)
                pastas.append((caminho, tamanho))
                dirs.remove('node_modules')
    except PermissionError:
        pass

    pastas.sort(key=lambda x: x[1], reverse=True)
    return pastas
