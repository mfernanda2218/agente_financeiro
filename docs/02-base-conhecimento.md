# Base de Conhecimento

O agente utiliza quatro fontes de dados:

> **Observação:** os arquivos em `data/` servem como exemplos. Na aplicação, os dados são mantidos em `st.session_state` (preenchidos via formulários ou uploads) e não são gravados automaticamente nesses arquivos.

## Transações

Arquivo: transacoes.csv

Contém:

- data
- valor
- categoria
- descrição

Utilizado para:

- análise de gastos
- identificação de padrões

---

## Perfil do Investidor

Arquivo: perfil_investidor.json

Contém:

- idade
- renda
- objetivo financeiro
- perfil de risco

Utilizado para:

- personalização das recomendações

---

## Produtos Financeiros

Arquivo: produtos_financeiros.json

Contém:

- nome do produto
- tipo
- risco
- retorno estimado

Utilizado para:

- sugerir investimentos compatíveis

---

## Indicadores Econômicos

Fonte: tabela `indicadores_economicos` no PostgreSQL (preenchida por um pipeline ETL externo).

Contém:

- Selic (meta anual)
- IPCA (mensal)

Utilizado para:

- contextualizar recomendações de investimento
- exibição no painel "Indicadores" da sidebar

Se o banco estiver indisponível, o app usa valores estimados (Selic 13,75%, IPCA 0,56%).