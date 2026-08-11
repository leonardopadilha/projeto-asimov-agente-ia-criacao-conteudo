# Agente Criador de Conteúdo

Agente de IA (copywriter) que gera roteiros de Reels modelando o estilo de escrita de criadores de conteúdo específicos. Ele pesquisa informações atuais na web, lê exemplos reais de roteiros já transcritos de cada creator e escreve novos hooks e reels imitando o tom, vocabulário e ritmo do creator escolhido.

## Como funciona

1. **`transcripter.py`** — varre a pasta `videos/<creator>/`, extrai o áudio de cada `.mp4` com o `ffmpeg` e transcreve usando a Groq (Whisper). O resultado é salvo em `<creator>.json`, um dicionário `{ "arquivo.mp4": "transcrição..." }`.
2. **`tools.py`** — define a ferramenta `ler_transcricoes`, que recebe o nome de um creator e devolve todas as transcrições dele já concatenadas em uma única string markdown (`Transcript 1 ... Transcript 2 ...`).
3. **`agent.py`** — monta o agente `copywriter` (modelo `gpt-4.1-mini`), com:
   - `TavilyTools` para pesquisa na web;
   - `ler_transcricoes` para buscar exemplos de roteiros de um creator;
   - histórico de conversa e sessões persistidos em SQLite (`tmp/storage.db`);
   - instruções de comportamento em `prompts/copywriter.md`.
   O agente é servido via **AgentOS**, com uma API local acessível pela UI hospedada em [os.agno.com](https://os.agno.com).

## Estrutura do projeto

```
agent.py              # monta e serve o agente copywriter (AgentOS)
transcripter.py        # transcreve os vídeos de videos/<creator>/*.mp4 para <creator>.json
tools.py               # ferramenta ler_transcricoes usada pelo agente
prompts/copywriter.md  # instruções (system prompt) do agente
videos/<creator>/      # vídeos .mp4 de cada creator
<creator>.json         # transcrições geradas pelo transcripter.py
requirements.txt        # dependências do projeto
```

## Pré-requisitos

- Python 3.11+
- `ffmpeg.exe` (já incluso na raiz do projeto, usado pelo `transcripter.py`)
- Chaves de API:
  - `OPENAI_API_KEY` — modelo do agente (`gpt-4.1-mini`)
  - `TAVILY_API_KEY` — busca na web (`TavilyTools`)
  - `GROQ_API_KEY` — transcrição de áudio (`transcripter.py`)

## Instalação

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Copie `.env.example` para `.env` e preencha as chaves acima:

```
OPENAI_API_KEY=
TAVILY_API_KEY=
GROQ_API_KEY=
```

## Uso

### 1. Transcrever vídeos de um creator

Coloque os `.mp4` em `videos/<nome-do-creator>/` e rode:

```powershell
python transcripter.py
```

Isso gera (ou atualiza) `<nome-do-creator>.json` na raiz do projeto com as transcrições de todos os vídeos daquele creator.

### 2. Rodar o agente

```powershell
python agent.py
```

O servidor sobe em `http://localhost:7778`. Para usar a interface de chat:

1. Acesse [os.agno.com](https://os.agno.com)
2. Informe o endpoint `http://localhost:7778`
3. Converse com o agente `copywriter`

`debug_mode=True` está ativo em `agent.py`, então o terminal também exibe logs detalhados de cada chamada de ferramenta (`web_search_using_tavily`, `ler_transcricoes`) durante a execução.
