# Agno Intro

Este é um projeto introdutório para explorar a criação de Agentes e Workflows de IA usando a biblioteca [Agno](https://github.com/agno-agi/agno) (anteriormente Phidata).

Repositório dos estudos do curso de Engenheiro de Agentes de IA da Asimov

## Estrutura do Projeto

O repositório contém exemplos básicos de como configurar e utilizar diferentes ferramentas com LLMs (Large Language Models), especificamente utilizando modelos da Groq e OpenAI.

### Arquivos Principais

- **`00_my_llm_call.py`**: Demonstra a criação de um fluxo de trabalho (`Workflow`) que utiliza múltiplos agentes (um Pesquisador com `DuckDuckGoTools` e um Escritor) para criar um post de blog sobre AI Agents.
- **`1.1.researcher.py`**: Um agente simples configurado com o modelo `llama-3.3-70b-versatile` da Groq e `TavilyTools` para realizar pesquisas na web (ex: buscar a temperatura atual).
- **`1.2.analista.py`**: Um agente analista utilizando `YFinanceTools` para buscar cotações de ações financeiras (ex: Petrobras) e formatar a saída em tabelas.

## Instalação e Execução

Este projeto utiliza `uv` para gerenciamento de dependências, conforme definido no `pyproject.toml` e `uv.lock`.

### Pré-requisitos

1. Python 3.12+ (conforme `requires-python` no `pyproject.toml`)
2. Chaves de API configuradas em um arquivo `.env` na raiz do projeto (como `GROQ_API_KEY`, etc., dependendo das ferramentas).

### Configurando o Ambiente

```bash
# Caso o uv não esteja instalado:
# curl -LsSf https://astral.sh/uv/install.sh | sh

# Sincronizar as dependências e criar o ambiente virtual
uv sync

# Ativar o ambiente virtual
source .venv/bin/activate

# caso queria atualizar as bibliotecas
uv lock --update
```

### Rodando os Exemplos

Tendo ativado seu ambiente virtual, execute os scripts para ver os agentes em ação:

```bash
# Executa o workflow de criação de conteúdo num blog
python 00_my_llm_call.py

# Um agente de pesquisa da web
python 1.1.researcher.py

# Um agente com ferramentas do Yahoo Finance
python 1.2.analista.py
```
