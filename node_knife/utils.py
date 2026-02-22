"""Funcoes auxiliares para calculo de tamanho e manipulacao de caminhos."""

import os
from pathlib import Path


def calcular_tamanho_mb(pasta: str) -> float:
    """Calcula o tamanho total de um diretorio em MB."""
    total = 0
    try:
        for dirpath, _, filenames in os.walk(pasta):
            for f in filenames:
                try:
                    total += os.path.getsize(os.path.join(dirpath, f))
                except (FileNotFoundError, PermissionError, OSError):
                    pass
    except Exception:
        pass
    return total / (1024 * 1024)


def formatar_tamanho(tamanho_mb: float) -> str:
    """Formata tamanho em MB/GB de forma legivel."""
    if tamanho_mb >= 1024:
        return f"{tamanho_mb / 1024:.2f} GB"
    return f"{tamanho_mb:.2f} MB"


def diretorio_padrao() -> Path:
    """Retorna o diretorio padrao cross-platform (home do usuario)."""
    return Path.home() / "Documents"


def parse_selecao(entrada: str, total: int) -> list[int]:
    """
    Converte entrada do usuario em lista de indices (0-based).

    Aceita formatos: 'all', '1,3,5', '1-5', '1,3-5,8'
    """
    entrada = entrada.strip().lower()

    if entrada in ('all', 'todos', 'a', 't', '*'):
        return list(range(total))

    indices = set()
    partes = entrada.replace(' ', '').split(',')

    for parte in partes:
        if not parte:
            continue
        if '-' in parte:
            limites = parte.split('-', 1)
            try:
                inicio = int(limites[0]) - 1
                fim = int(limites[1]) - 1
                for i in range(inicio, fim + 1):
                    if 0 <= i < total:
                        indices.add(i)
            except ValueError:
                continue
        else:
            try:
                idx = int(parte) - 1
                if 0 <= idx < total:
                    indices.add(idx)
            except ValueError:
                continue

    return sorted(indices)
