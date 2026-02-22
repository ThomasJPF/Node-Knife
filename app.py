#!/usr/bin/env python3
"""Node Knife - Limpador avancado de node_modules."""

from node_knife.cli import run

if __name__ == "__main__":
    try:
        run()
    except KeyboardInterrupt:
        print("\n\n\033[91m⚠️  Operação interrompida pelo usuário.\033[0m")
    except Exception as e:
        print(f"\n\033[91m❌ Erro fatal: {e}\033[0m")
