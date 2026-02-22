"""Logica de remocao de pastas node_modules."""

import os
import sys
import shutil
import subprocess
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed

from node_knife.display import Display
from node_knife.utils import formatar_tamanho


def _remover_pasta_rapido(caminho: str) -> None:
    """
    Remove uma pasta usando o metodo mais rapido disponivel no SO.
    No Windows, rmdir /s /q e significativamente mais rapido que shutil.rmtree.
    """
    if sys.platform == 'win32':
        resultado = subprocess.run(
            ['rmdir', '/s', '/q', caminho],
            shell=True,
            capture_output=True,
        )
        if resultado.returncode != 0:
            shutil.rmtree(caminho)
    else:
        shutil.rmtree(caminho)


class Remover:
    """Gerencia a remocao paralela de pastas com progresso thread-safe."""

    def __init__(self, display: Display):
        self._display = display
        self._lock = threading.Lock()
        self.total_removido = 0
        self.total_tamanho = 0.0
        self.erros: list[tuple[str, str]] = []
        self._processado = 0
        self._total_pastas = 0

    def _remover_uma(self, caminho: str, tamanho_mb: float) -> bool:
        try:
            _remover_pasta_rapido(caminho)

            with self._lock:
                self.total_removido += 1
                self.total_tamanho += tamanho_mb
                self._processado += 1
                self._display.progresso(
                    self._processado, self._total_pastas, caminho
                )

            return True
        except Exception as e:
            with self._lock:
                self.erros.append((caminho, str(e)))
                self._processado += 1
                self._display.progresso(
                    self._processado, self._total_pastas, caminho
                )
            return False

    def executar(
        self,
        pastas_com_tamanho: list[tuple[str, float]],
        max_workers: int = 4,
    ):
        """Remove as pastas em paralelo com barra de progresso."""
        self._total_pastas = len(pastas_com_tamanho)
        self._processado = 0

        self._display.print(
            f"\n🚀 Iniciando remoção em paralelo "
            f"({max_workers} threads)...\n"
        )
        self._display.progresso(0, self._total_pastas)

        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = {
                executor.submit(self._remover_uma, caminho, tamanho): caminho
                for caminho, tamanho in pastas_com_tamanho
            }
            for future in as_completed(futures):
                future.result()

        self._display.progresso_fim()
