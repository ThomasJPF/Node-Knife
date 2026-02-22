"""Saida formatada e thread-safe para o terminal."""

import threading
import sys
import shutil


class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'


class Display:
    """Gerencia toda a saida do terminal de forma thread-safe."""

    def __init__(self):
        self._lock = threading.Lock()
        self._terminal_width = shutil.get_terminal_size((80, 20)).columns

    def print(self, *args, **kwargs):
        """Print thread-safe que serializa toda saida no stdout."""
        with self._lock:
            print(*args, **kwargs)
            sys.stdout.flush()

    def banner(self):
        art = f"""
{Colors.CYAN}{Colors.BOLD}
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║   ███╗   ██╗ ██████╗ ██████╗ ███████╗                   ║
║   ████╗  ██║██╔═══██╗██╔══██╗██╔════╝                   ║
║   ██╔██╗ ██║██║   ██║██║  ██║█████╗                     ║
║   ██║╚██╗██║██║   ██║██║  ██║██╔══╝                     ║
║   ██║ ╚████║╚██████╔╝██████╔╝███████╗                   ║
║   ╚═╝  ╚═══╝ ╚═════╝ ╚═════╝ ╚══════╝                   ║
║                                                           ║
║   ██╗  ██╗███╗   ██╗██╗███████╗███████╗                 ║
║   ██║ ██╔╝████╗  ██║██║██╔════╝██╔════╝                 ║
║   █████╔╝ ██╔██╗ ██║██║█████╗  █████╗                   ║
║   ██╔═██╗ ██║╚██╗██║██║██╔══╝  ██╔══╝                   ║
║   ██║  ██╗██║ ╚████║██║██║     ███████╗                 ║
║   ╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝╚═╝     ╚══════╝                 ║
║                                                           ║
║        🔪 Limpador Avançado de node_modules 🔪           ║
║                  v3.0 - Turbo Edition                    ║
╚═══════════════════════════════════════════════════════════╝
{Colors.ENDC}"""
        self.print(art)

    def separator(self):
        self.print(f"{Colors.BLUE}{'=' * 60}{Colors.ENDC}")

    def info(self, msg: str):
        self.print(f"{Colors.CYAN}{msg}{Colors.ENDC}")

    def success(self, msg: str):
        self.print(f"{Colors.GREEN}{msg}{Colors.ENDC}")

    def warning(self, msg: str):
        self.print(f"{Colors.YELLOW}{msg}{Colors.ENDC}")

    def error(self, msg: str):
        self.print(f"{Colors.RED}{msg}{Colors.ENDC}")

    def bold(self, msg: str):
        self.print(f"{Colors.BOLD}{msg}{Colors.ENDC}")

    def tabela_pastas(self, pastas_com_tamanho: list[tuple[str, float]]):
        """Mostra tabela numerada das pastas encontradas, ordenada por tamanho."""
        from node_knife.utils import formatar_tamanho

        self.print()
        self.separator()
        self.print(
            f"{Colors.BOLD}{Colors.CYAN}"
            f"{'#':>4}  {'Tamanho':>10}  Caminho"
            f"{Colors.ENDC}"
        )
        self.separator()

        for i, (caminho, tamanho_mb) in enumerate(pastas_com_tamanho, 1):
            tam_str = formatar_tamanho(tamanho_mb)
            cor = Colors.RED if tamanho_mb >= 500 else (
                Colors.YELLOW if tamanho_mb >= 100 else Colors.GREEN
            )
            self.print(
                f"  {Colors.BOLD}{i:>3}{Colors.ENDC}  "
                f"{cor}{tam_str:>10}{Colors.ENDC}  "
                f"{caminho}"
            )

        self.separator()
        total_mb = sum(t for _, t in pastas_com_tamanho)
        self.print(
            f"  {Colors.BOLD}Total: {formatar_tamanho(total_mb)} "
            f"em {len(pastas_com_tamanho)} pasta(s){Colors.ENDC}"
        )
        self.print()

    def progresso(self, atual: int, total: int, pasta_atual: str = ""):
        """Mostra barra de progresso thread-safe."""
        largura_barra = 30
        preenchido = int(largura_barra * atual / total) if total > 0 else 0
        vazio = largura_barra - preenchido
        barra = "█" * preenchido + "░" * vazio
        percentual = (atual / total * 100) if total > 0 else 0

        nome_curto = pasta_atual
        max_nome = self._terminal_width - 55
        if len(nome_curto) > max_nome > 0:
            nome_curto = "..." + nome_curto[-(max_nome - 3):]

        with self._lock:
            sys.stdout.write(
                f"\r  [{Colors.GREEN}{barra}{Colors.ENDC}] "
                f"{atual}/{total} ({percentual:.0f}%) {nome_curto}"
                f"{' ' * 10}"
            )
            sys.stdout.flush()

    def progresso_fim(self):
        with self._lock:
            sys.stdout.write("\r" + " " * self._terminal_width + "\r")
            sys.stdout.flush()

    def resumo(self, removidos: int, tamanho_total_mb: float, tempo: float,
               erros: list[tuple[str, str]]):
        """Mostra resumo final da operacao."""
        from node_knife.utils import formatar_tamanho

        self.print()
        self.separator()
        self.print(
            f"{Colors.CYAN}{Colors.BOLD}📊 RESUMO DA OPERAÇÃO{Colors.ENDC}"
        )
        self.separator()
        self.print()
        self.print(
            f"  {Colors.GREEN}✅ Pastas removidas:{Colors.ENDC} "
            f"{Colors.BOLD}{removidos}{Colors.ENDC}"
        )
        self.print(
            f"  {Colors.YELLOW}💾 Espaço liberado:{Colors.ENDC} "
            f"{Colors.BOLD}{formatar_tamanho(tamanho_total_mb)}{Colors.ENDC}"
        )
        self.print(
            f"  {Colors.BLUE}⏱️  Tempo total:{Colors.ENDC} "
            f"{Colors.BOLD}{tempo:.2f}s{Colors.ENDC}"
        )

        if erros:
            self.print(
                f"\n  {Colors.RED}⚠️  Erros encontrados: "
                f"{len(erros)}{Colors.ENDC}"
            )
            for caminho, erro in erros[:5]:
                self.print(f"  {Colors.RED}  • {caminho}{Colors.ENDC}")
                self.print(f"  {Colors.RED}    {erro}{Colors.ENDC}")
            if len(erros) > 5:
                self.print(
                    f"  {Colors.RED}  ... e mais {len(erros) - 5} "
                    f"erros{Colors.ENDC}"
                )

        self.print(
            f"\n  {Colors.GREEN}{Colors.BOLD}✨ Operação finalizada!"
            f"{Colors.ENDC}"
        )
        self.separator()
        self.print()

    def resumo_dry_run(self, pastas_com_tamanho: list[tuple[str, float]]):
        """Mostra resumo do modo dry-run (previa)."""
        from node_knife.utils import formatar_tamanho

        total_mb = sum(t for _, t in pastas_com_tamanho)
        self.print()
        self.separator()
        self.print(
            f"{Colors.CYAN}{Colors.BOLD}"
            f"📊 PRÉVIA (DRY-RUN) - Nada foi removido"
            f"{Colors.ENDC}"
        )
        self.separator()
        self.print()
        self.print(
            f"  {Colors.YELLOW}📦 Pastas encontradas:{Colors.ENDC} "
            f"{Colors.BOLD}{len(pastas_com_tamanho)}{Colors.ENDC}"
        )
        self.print(
            f"  {Colors.YELLOW}💾 Espaço que seria liberado:{Colors.ENDC} "
            f"{Colors.BOLD}{formatar_tamanho(total_mb)}{Colors.ENDC}"
        )
        self.print(
            f"\n  {Colors.DIM}Execute sem --dry-run para remover.{Colors.ENDC}"
        )
        self.separator()
        self.print()
