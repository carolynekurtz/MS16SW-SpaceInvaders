# Guia de contribuicao

Este guia descreve como preparar o ambiente, executar o jogo, rodar os testes e propor alteracoes no Space Invaders.

## Requisitos

- Python 3.8 ou superior
- Git
- VS Code (recomendado)
- pip

## Configuracao do ambiente

No Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

No Linux ou macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

No VS Code, selecione o interpretador da pasta `.venv`. As configuracoes versionadas em `.vscode/` habilitam o pytest e preparam os testes para ambientes sem janela ou dispositivo de audio.

## Executar o jogo

Com o ambiente virtual ativado:

```bash
python spaceinvaders.py
```

Use `ENTER` ou `SPACE` para iniciar, as setas para mover e `ESC` para sair.

## Executar os testes

```bash
python -m pytest
```

Os testes usam os drivers dummy do SDL e nao abrem uma janela nem dependem de audio fisico.

Para executar um arquivo ou teste especifico:

```bash
python -m pytest tests/test_entities.py -q
python -m pytest tests/test_game_rules.py -q
```

## Testes de mutacao

Os testes de mutacao alteram temporariamente o codigo para verificar se a suite detecta mudancas nas regras:

```bash
python -m mutmut run
python -m mutmut results
```

Uma mutacao sobrevivente indica que a suite precisa de um caso de teste mais especifico. Os artefatos de execucao ficam fora do controle de versao.

## Atualizar o changelog

O changelog possui uma secao gerada a partir do historico Git. Para atualiza-la:

```bash
python scripts/update_changelog.py
```

Depois revise a secao `Unreleased`, acrescente o contexto da mudanca e verifique o diff antes de criar o commit.

## Padrao de commits

Use mensagens curtas no imperativo, com um prefixo de tipo:

- `feat: adiciona ...`
- `fix: corrige ...`
- `test: cobre ...`
- `docs: atualiza ...`
- `chore: ajusta ...`

Exemplo:

```text
test: cobre colisao entre tiro e invasor
```

Cada commit deve conter uma mudanca coerente, ser executavel quando possivel e passar pela suite de testes.

## Fluxo de contribuicao

1. Crie uma branch a partir da principal.
2. Prepare o ambiente seguindo este guia.
3. Implemente a mudanca com testes ou documentacao correspondente.
4. Execute `python -m pytest`.
5. Atualize o `CHANGELOG.md` quando a mudanca for relevante.
6. Abra um pull request descrevendo o problema, a solucao e as evidencias de validacao.

Nao altere regras de jogo sem documentar o impacto e sem incluir uma evidencia executavel.
