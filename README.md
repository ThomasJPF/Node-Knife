<img width="814" height="534" alt="image" src="https://github.com/user-attachments/assets/a4157f43-40d7-469c-8cb9-461f319cd6c7" />




# 🔪 Node Knife - Limpador de node_modules

> *"Porque ninguém merece ter 50GB de node_modules ocupando o HD"*

## O que é essa bagaça?

Cara, se você é dev e trabalha com Node.js, você já sabe o drama: essas pastas `node_modules` ficam espalhadas por todo canto do seu PC, ocupando um espaço absurdo. Esse script aqui é pra resolver essa bagunça de uma vez por todas!

O **Node Knife** é um limpador turbinado que:
- 🔍 Vasculha seu PC inteiro procurando essas node_modules perdidas
- 📊 Mostra uma tabela com tamanho de cada pasta (ordenada do maior pro menor)
- 🎯 Permite escolher quais pastas quer remover (ou remove tudo de uma vez)
- 🚀 Deleta tudo em paralelo (threads configuráveis)
- 👀 Tem modo prévia (dry-run) pra você ver antes de deletar
- 🖥️ Funciona em Windows, Linux e macOS

## Como usar essa maravilha?

### Modo interativo (do jeitão clássico):
```bash
python app.py
```

O script vai te guiar passo a passo: pede o diretório, mostra a tabela e deixa você escolher o que apagar.

### Modo direto com argumentos:
```bash
# Prévia sem deletar nada
python app.py --path ~/projetos --dry-run

# Remove tudo sem perguntar (modo automação)
python app.py --path C:\dev\projetos --yes

# Usando 8 threads pra ir mais rápido
python app.py -p ~/projetos -w 8 -y

# Ver a versão
python app.py --version
```

### Argumentos disponíveis:

| Argumento | Atalho | Descrição |
|-----------|--------|-----------|
| `--path`  | `-p`   | Diretório onde estão seus projetos |
| `--dry-run` | `-d` | Mostra o que seria removido sem deletar nada |
| `--workers` | `-w` | Número de threads paralelas (padrão: 4) |
| `--yes`   | `-y`   | Pula confirmações e remove tudo |
| `--version` | `-v` | Mostra a versão |

### Seleção interativa:

Depois do scan, aparece uma tabela numerada. Você pode selecionar assim:

```
🎯 Seleção: all          → remove tudo
🎯 Seleção: 1,3,5        → remove apenas as pastas 1, 3 e 5
🎯 Seleção: 1-10         → remove as pastas de 1 a 10
🎯 Seleção: 1,3-5,8      → mistura de individual e range
```

## Exemplo de saída:

```
============================================================
  #     Tamanho  Caminho
============================================================
    1     1.20 GB  C:\dev\meu-monorepo\node_modules
    2   714.70 MB  C:\dev\crm\node_modules
    3   559.26 MB  C:\dev\dashboard\node_modules
    4   457.03 MB  C:\dev\app-web\node_modules
    5     4.02 MB  C:\dev\util\node_modules
============================================================
  Total: 2.90 GB em 5 pasta(s)

Quais pastas deseja remover?
  Exemplos: all | 1,3,5 | 1-5 | 2,4-8,10
🎯 Seleção: 1-3

  [██████████████████████████████] 3/3 (100%)

============================================================
📊 RESUMO DA OPERAÇÃO
============================================================

  ✅ Pastas removidas: 3
  💾 Espaço liberado: 2.46 GB
  ⏱️  Tempo total: 42.15s

  ✨ Operação finalizada!
============================================================
```

## ⚠️ Avisos importantes:

- **NÃO** deleta seus arquivos de código (package.json, src/, etc.)
- **SÓ** remove as pastas `node_modules`
- Depois de rodar, é só fazer `npm install` nos projetos pra baixar tudo de novo
- Funciona em Windows, Linux e macOS

## Estrutura do projeto:

```
Node-Knife/
  app.py                  # Ponto de entrada
  node_knife/
    __init__.py           # Versão do pacote
    cli.py                # Argumentos e fluxo interativo
    scanner.py            # Busca de node_modules
    remover.py            # Remoção paralela (rmdir no Windows)
    display.py            # Saída formatada e thread-safe
    utils.py              # Funções auxiliares
  requirements.txt
  .gitignore
  README.md
```

## Contribuições

Achou algum bug? Quer melhorar alguma coisa? Manda um PR aí que eu analiso!

---

**Feito com ☕ e muito ódio pelas node_modules**
