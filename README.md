# Agente Financeiro Inteligente

Assistente financeiro pessoal desenvolvido com Streamlit e API do Groq. Analisa transações financeiras, sugere produtos de investimento com base no perfil do usuário e exibe indicadores econômicos (Selic e IPCA) em uma interface web interativa.

🔗 **Acesse o app em produção:** [agentefinanceirointeligente.streamlit.app](https://agentefinanceirointeligente.streamlit.app/)

---

## Funcionalidades

### Chat com LLM
- Interface de chat com histórico de conversa na sessão
- Respostas baseadas em contexto: perfil do investidor, transações e produtos financeiros
- Integração com a API do Groq (modelo `llama-3.3-70b-versatile`)

### Gestão de Dados (Sidebar)
- **Perfil do investidor**: formulário com nome, idade, renda, patrimônio, perfil de risco, objetivos e experiência. Também aceita importação via JSON
- **Transações**: upload de arquivo CSV (colunas: `data`, `valor`, `categoria`, `descricao` — valores negativos = despesas, positivos = receitas) ou cadastro manual com tipo Despesa/Receita. Exibe as transações carregadas
- **Produtos financeiros**: upload de catálogo via JSON ou cadastro manual de produtos (nome, tipo, risco, rentabilidade, investimento mínimo, liquidez)

### Análise de Gastos
- Métricas: total de receitas, despesas, saldo e quantidade de transações
- Gráficos de gastos por categoria (matplotlib)
- Detalhamento por categoria com percentual do total
- Identificação de padrões: maior gasto, categoria mais frequente, ticket médio, dias com gastos
- Comparação de gastos entre períodos (últimas 7 transações vs. transações anteriores)
- Botões para carregar transações/produtos de exemplo
- Tolerância a dados inválidos: datas e valores inválidos são ignorados com aviso, sem quebrar a interface

### Indicadores Econômicos
- Consulta a indicadores (Selic e IPCA) em banco PostgreSQL
- Fallback com valores simulados quando o banco não está disponível
- Exibição dos indicadores na aba "Indicadores" da sidebar

> **Persistência:** perfil, transações e produtos ficam armazenados apenas na sessão do Streamlit (`st.session_state`). Eles não são gravados automaticamente nos arquivos de `data/` — os arquivos existentes servem como exemplos, carregados pelos botões "Carregar exemplo" / "Carregar produtos padrão".

---

## Pré-requisitos

- **Python 3.8+**
- **Chave de API do Groq** (obrigatória)
- **PostgreSQL** (opcional - para consulta de indicadores econômicos)
- **Tabela `indicadores_economicos`** populada por um pipeline ETL externo (se usar PostgreSQL)

---

## Instalação

### 1. Clone o repositório:

```bash
git clone <repositório>
cd agente_financeiro
```

### 2. Crie e ative o ambiente virtual:

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instale as dependências:

```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente:

Crie um arquivo `.env` na raiz do projeto:

```bash
# API Groq (obrigatório)
GROQ_API_KEY=sua_chave_api_aqui

# PostgreSQL (opcional - para indicadores econômicos)
DB_HOST=localhost
DB_PORT=5432
DB_NAME=bd_pipeline_etl
DB_USER=postgres
DB_PASSWORD=sua_senha_aqui

# Logging (opcional - padrão: INFO)
LOG_LEVEL=INFO
```

**Obtendo a chave da API Groq:**
1. Acesse [console.groq.com](https://console.groq.com)
2. Faça login ou crie uma conta
3. Vá para API Keys e gere uma nova chave

**Sobre o PostgreSQL (opcional):**
- Se você possui um pipeline ETL que popula a tabela `indicadores_economicos`, configure as credenciais correspondentes
- Se não configurar o banco, o app usa valores simulados de Selic (13,75%) e IPCA (0,56%)

---

## Executando o Projeto

```bash
streamlit run src/app.py
```

O aplicativo estará disponível em `http://localhost:8501`

---

## Testes

```bash
pip install -r requirements-dev.txt
pytest tests/ -q
```

Os testes cobrem o carregamento dos dados de exemplo, a montagem do contexto
enviado ao LLM e o fallback de indicadores econômicos.

---

## Estrutura do Projeto

```
agente_financeiro/
├── src/
│   ├── components/             # Componentes da interface Streamlit
│   │   ├── analise_gastos.py   # Gráficos e métricas de gastos
│   │   ├── perfil_upload.py    # Formulário e upload do perfil do investidor
│   │   ├── produtos_upload.py  # Gestão do catálogo de produtos
│   │   ├── transacoes_upload.py # Upload CSV e cadastro manual de transações
│   │   └── __init__.py          # Exporta os componentes da interface
│   ├── app.py                  # Aplicação principal Streamlit
│   ├── config.py               # Configurações e caminhos de arquivos
│   ├── data_loader.py          # Carregamento de dados locais (CSV/JSON)
│   ├── db_indicadores.py       # Consulta a indicadores no PostgreSQL + fallback
│   ├── llm_client.py           # Cliente da API Groq e construção de contexto
│   └── styles.css              # Estilos customizados da interface
├── data/                       # Dados de exemplo (transações, perfil, produtos)
├── docs/                       # Documentação adicional do projeto
├── .env                        # Variáveis de ambiente (não versionado)
├── .gitignore
├── requirements.txt            # Dependências Python
└── README.md
```

---

## Variáveis de Ambiente

| Variável | Obrigatória | Descrição |
|---|---|---|
| `GROQ_API_KEY` | Sim | Chave de API do Groq |
| `DB_HOST` | Não | Host do PostgreSQL (padrão: `localhost`) |
| `DB_PORT` | Não | Porta do PostgreSQL (padrão: `5432`) |
| `DB_NAME` | Não | Nome do banco (padrão: `bd_pipeline_etl`) |
| `DB_USER` | Não | Usuário do banco (padrão: `postgres`) |
| `DB_PASSWORD` | Não | Senha do banco |
| `LOG_LEVEL` | Não | Nível de logging (padrão: `INFO`) |
