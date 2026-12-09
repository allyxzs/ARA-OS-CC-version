# 🚀 ARA OS CC — 5.0

<p align="center">
  <img src="https://img.shields.io/badge/ARA_OS_CC-5.0-6a5af9?style=for-the-badge" alt="ARA OS CC 5.0">
  <img src="https://img.shields.io/badge/Python-3.11+-3776ab?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/Flask-3.x-000000?style=for-the-badge&logo=flask" alt="Flask 3.x">
  <img src="https://img.shields.io/badge/Testes-30_passando-4ade80?style=for-the-badge" alt="30 testes passando">
  <img src="https://img.shields.io/badge/Leve-sem_deps_pesadas-4ade80?style=for-the-badge" alt="Leve, sem dependências pesadas">
</p>

<p align="center"><b>Painel desktop de monitoramento, automação e chat — que finalmente roda.</b><br>
Dashboard com CPU, memória, disco e GPU, regras de automação, tarefas agendadas, Code Creator e chat com a ARA. Tudo local, no seu computador.</p>

<p align="center">
  <img src="assets/demo.gif" alt="Demonstração do ARA OS CC 5.0" width="800">
</p>

---

## ✨ O que mudou na 5.0

A 4.0 tinha um problema grave: **o painel não funcionava**. O JavaScript do dashboard tinha um erro de sintaxe (`\n` dentro de uma regex virava quebra de linha de verdade), então nenhum script rodava — sem dados, sem abas, sem chat, sem nada. A 5.0 conserta isso e destrava o resto:

| Antes (4.0) | Agora (5.0) |
|---|---|
| Painel todo quebrado por erro de sintaxe no JS | Dashboard carrega dados, gráficos e abas de verdade |
| `python run_ara_desktop.py` — arquivo não existia | `python run.py` funciona, com `--port` e `--api-only` |
| Só instalava com ChatterBot, spacy, googletrans… | Roda só com `flask` + `psutil`; o resto é opcional |
| Importar o app treinava 4 corpus e criava um banco de 9 MB | Chat local sem dependências; ChatterBot só se instalado |
| Botão "Assistente de IA" chamava `/ai-assist`, que não existia (404) | Rota criada: revisa o código e sugere melhorias |
| "Limpar temporários" era simulação (não limpava nada) | Limpa arquivos temporários de verdade (até 200 por vez) |
| Code Creator devolvia sempre o mesmo "Hello, World!" | Gera código funcional: fatorial, fibonacci, primo, soma, ler/escrever arquivo, requisição HTTP, calculadora, média… |
| Bancos de 16 MB e `.pyc` commitados no repo | `.gitignore` novo e lixo removido — repo de 23 MB para 7,5 MB |
| `ara/ui/main_window.py` vazio (0 linhas) | Janela desktop implementada |
| Teste interativo que não rodava em CI | 30 testes automatizados + CI no GitHub Actions |

## 🖥️ O painel

![Dashboard](assets/print-dashboard.png)

- **Dashboard** — CPU, memória, disco e GPU ao vivo (gráficos Plotly), informações do sistema, rede, temperatura, bateria e processos.
- **Architecture** — regras de automação (ex.: "se CPU > 80%, notificar"), tarefas agendadas, histórico e ferramentas de manutenção.
- **Code Creator** — mini editor (CodeMirror) que gera código funcional a partir de uma descrição, em Python ou JavaScript, com botão de revisão automática.

![Code Creator](assets/print-code.png)

- **Chat** — converse com a ARA. Comandos do sistema: `!status`, `!processos`, `!executar <código>`, `!limpar_temp`, `!rede`, `!ajuda`. Sem o ChatterBot instalado, um assistente local responde tudo isso sem baixar nada.

![Chat](assets/print-chat.png)

- **Settings** — tema claro/escuro, idioma (pt-BR/en), cores do painel e dos gráficos.

## 🚀 Como rodar

```bash
# 1. Crie um ambiente virtual (recomendado)
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 2. Instale as dependências (só flask + psutil)
pip install -r requirements.txt

# 3. Rode!
python run.py
```

O painel abre em **http://127.0.0.1:5000** — numa janela desktop, se o `pywebview` estiver instalado, ou no navegador, se não estiver.

```bash
python run.py --port 8080    # outra porta
python run.py --api-only     # só o servidor, sem janela
```

> **Dependências opcionais:** `pywebview` (janela desktop), `GPUtil` (leitura da GPU), `chatterbot` (chat com IA por corpus — exige Python ≤ 3.10) e `googletrans` (tradução). Cada recurso detecta a falta delas e usa um fallback embutido. Nada disso é obrigatório.

## 🧪 Testes

```bash
pip install pytest
python -m pytest tests/ -q
```

30 testes cobrindo o executor de código, os comandos do chat, o assistente local, o sistema de chat e todos os endpoints da API Flask (`/`, `/system-data`, `/generate-code`, `/ai-assist`, `/chat`, `/clean-temp-files`, `/save-config`, `/reset-config`, `/task-history`). O CI roda tudo no Python 3.11 e 3.12 a cada push.

## 🗂️ Estrutura

```
ARA-OS-CC-version/
├── run.py                  # ponto de entrada — python run.py
├── requirements.txt        # só flask + psutil (o resto é opcional)
├── ara_config.json         # tema, cores e idioma do painel
├── ara/
│   ├── core/
│   │   ├── araos12.py      # app Flask + painel (versão atual, 5.0)
│   │   ├── araos.py … araos11.py  # evolução do núcleo (histórico)
│   │   ├── chat_system.py  # chat (ChatterBot ou assistente local)
│   │   ├── fallback_chat.py# assistente local sem dependências
│   │   ├── command_handlers.py  # comandos !status, !processos…
│   │   └── executor.py     # executa código Python com timeout
│   └── ui/
│       └── main_window.py  # janela desktop (pywebview)
├── tests/                  # pytest — 30 testes
├── araos.txt               # versão BETA 0.37 em PyQt6 (histórico)
└── .github/workflows/ci.yml
```

## ⚠️ Notas honestas

- O **Code Creator** gera código a partir de modelos (não é um LLM): ele reconhece a intenção do pedido e devolve um exemplo funcional. O botão "Assistente de IA" faz revisão automática local (formatação + sugestões), não usa modelo externo.
- **"Reiniciar Sistema"** e **"Otimizar Disco"** no painel continuam sendo simulações de propósito — reiniciar o computador por um botão do painel seria perigoso demais para deixar real.
- O **ChatterBot** (chat com IA por corpus) continua suportado quando instalado, mas é uma biblioteca antiga: exige Python ≤ 3.10 e SQLAlchemy 1.x, e o treino inicial demora alguns minutos.
- Os arquivos `araos.py` até `araos11.py` e o `araos.txt` são a história do projeto e foram preservados como estão. A versão ativa é a `araos12.py` (5.0).

## 📜 Histórico

- **5.0** (2026-12-08) — super update: painel consertado, entrada `run.py`, dependências leves, chat local, `/ai-assist`, limpeza real, Code Creator funcional, 30 testes + CI, README novo.
- **4.0** (2025-08-16) — distribuição desktop com webview, Flask, monitoramento e chatbot.
- **0.37 BETA** — versão em PyQt6 guardada em `araos.txt`.

---

<p align="center">Feito com 💜 por <b>Tottenham A.C.</b> · ARA OS CC 5.0</p>
