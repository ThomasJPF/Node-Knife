"""Interface CLI: argumentos e fluxo interativo."""

import argparse
import time

from node_knife import __version__
from node_knife.display import Display, Colors
from node_knife.scanner import buscar_node_modules
from node_knife.remover import Remover
from node_knife.utils import diretorio_padrao, formatar_tamanho, parse_selecao


def criar_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="node-knife",
        description="🔪 Node Knife - Limpador avançado de node_modules",
    )
    parser.add_argument(
        "--path", "-p",
        type=str,
        default=None,
        help="Diretório onde estão seus projetos Node.js",
    )
    parser.add_argument(
        "--dry-run", "-d",
        action="store_true",
        help="Apenas mostra o que seria removido, sem deletar nada",
    )
    parser.add_argument(
        "--workers", "-w",
        type=int,
        default=4,
        help="Número de threads para remoção paralela (padrão: 4)",
    )
    parser.add_argument(
        "--yes", "-y",
        action="store_true",
        help="Pula confirmações (remove tudo automaticamente)",
    )
    parser.add_argument(
        "--version", "-v",
        action="version",
        version=f"Node Knife v{__version__}",
    )
    return parser


def _pedir_diretorio(display: Display) -> str | None:
    """Modo interativo: pede o diretorio ao usuario."""
    padrao = str(diretorio_padrao())
    display.info("📁 Informe o diretório onde estão seus projetos Node.js:")
    display.warning(f"   (Pressione Enter para usar: {padrao})")

    entrada = input(f"{Colors.BOLD}📂 Caminho: {Colors.ENDC}").strip()
    return entrada if entrada else padrao


def _confirmar(display: Display, diretorio: str) -> bool:
    """Pede confirmacao ao usuario."""
    display.bold(f"\n🎯 Diretório alvo: {diretorio}\n")
    resposta = input(
        f"{Colors.YELLOW}⚠️  Deseja continuar? (s/n): {Colors.ENDC}"
    ).lower()
    return resposta == 's'


def _selecionar_pastas(
    display: Display,
    pastas_com_tamanho: list[tuple[str, float]],
    auto_sim: bool,
) -> list[tuple[str, float]]:
    """Permite ao usuario selecionar quais pastas remover."""
    if auto_sim:
        return pastas_com_tamanho

    display.print(
        f"\n{Colors.BOLD}Quais pastas deseja remover?{Colors.ENDC}"
    )
    display.print(
        f"{Colors.DIM}  Exemplos: all | 1,3,5 | 1-5 | 2,4-8,10{Colors.ENDC}"
    )

    entrada = input(
        f"{Colors.BOLD}🎯 Seleção: {Colors.ENDC}"
    ).strip()

    if not entrada:
        return pastas_com_tamanho

    indices = parse_selecao(entrada, len(pastas_com_tamanho))

    if not indices:
        display.error("❌ Nenhuma pasta selecionada válida.")
        return []

    selecionadas = [pastas_com_tamanho[i] for i in indices]
    total_mb = sum(t for _, t in selecionadas)
    display.success(
        f"\n  ✓ {len(selecionadas)} pasta(s) selecionada(s) "
        f"({formatar_tamanho(total_mb)})"
    )
    return selecionadas


def run():
    """Ponto de entrada principal da CLI."""
    display = Display()
    parser = criar_parser()
    args = parser.parse_args()

    display.banner()

    # --- Obter diretorio ---
    if args.path:
        diretorio = args.path
    else:
        diretorio = _pedir_diretorio(display)

    import os
    if not os.path.isdir(diretorio):
        display.error(f"❌ Diretório não encontrado: {diretorio}")
        return

    # --- Confirmacao inicial (modo interativo) ---
    if not args.path and not args.yes:
        if not _confirmar(display, diretorio):
            display.error("❌ Operação cancelada.")
            return
    elif not args.yes:
        display.bold(f"\n🎯 Diretório alvo: {diretorio}\n")

    inicio = time.time()

    # --- Scan ---
    pastas = buscar_node_modules(diretorio, display)

    if not pastas:
        display.warning("\nℹ️  Nenhuma pasta node_modules encontrada.")
        return

    display.success(f"\n🎯 Total encontrado: {len(pastas)} pasta(s)")

    # --- Tabela de resultados ---
    display.tabela_pastas(pastas)

    # --- Dry-run: mostra previa e sai ---
    if args.dry_run:
        display.resumo_dry_run(pastas)
        return

    # --- Selecao ---
    selecionadas = _selecionar_pastas(display, pastas, args.yes)

    if not selecionadas:
        return

    # --- Remocao ---
    remover = Remover(display)
    remover.executar(selecionadas, max_workers=args.workers)

    tempo_total = time.time() - inicio
    display.resumo(
        remover.total_removido,
        remover.total_tamanho,
        tempo_total,
        remover.erros,
    )
