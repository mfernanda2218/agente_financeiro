"""Testes de sanidade do pipeline de dados e montagem de contexto."""
import pandas as pd

from src import config, data_loader, llm_client
from src.db_indicadores import get_indicadores_fallback


# ---------- config / data_loader ----------

def test_arquivos_de_dados_existem():
    assert config.TRANSACOES_FILE.exists()
    assert config.PERFIL_FILE.exists()
    assert config.PRODUTOS_FILE.exists()


def test_load_transacoes():
    df = data_loader.load_transacoes()
    assert list(df.columns) == ["data", "valor", "categoria", "descricao"]
    assert len(df) > 0
    assert pd.api.types.is_numeric_dtype(df["valor"])


def test_load_perfil_investidor():
    perfil = data_loader.load_perfil_investidor()
    assert isinstance(perfil, dict)
    assert perfil.get("nome")
    assert perfil.get("perfil_risco") in ["conservador", "moderado", "agressivo"]


def test_load_produtos_financeiros():
    produtos = data_loader.load_produtos_financeiros()
    assert isinstance(produtos, dict)
    assert len(produtos) > 0
    for prod in produtos.values():
        assert isinstance(prod, dict)
        assert prod.get("nome")
        assert prod.get("risco")


# ---------- llm_client ----------

def test_system_prompt_nao_vazio():
    prompt = llm_client.get_system_prompt()
    assert isinstance(prompt, str) and len(prompt) > 100


def test_build_api_messages_inclui_system_e_historico():
    msgs = llm_client._build_api_messages(
        [{"role": "user", "content": "oi"}, {"role": "assistant", "content": "olá"}],
        context_str="CONTEXTO_TESTE",
    )
    assert msgs[0]["role"] == "system"
    assert "CONTEXTO_TESTE" in msgs[0]["content"]
    assert [m["role"] for m in msgs[1:]] == ["user", "assistant"]


def test_build_context_com_dados():
    perfil = {"nome": "Teste", "idade": 30, "perfil_risco": "moderado",
              "renda_mensal": 5000, "patrimonio": 50000,
              "objetivos": ["aposentadoria"], "experiencia_investimento": "intermediario"}
    df = pd.DataFrame({
        "data": ["2024-01-01", "2024-01-02"],
        "valor": [2000.0, -100.0],
        "categoria": ["salario", "alimentacao"],
        "descricao": ["Salário", "Mercado"],
    })
    produtos = {"cdb": {"nome": "CDB", "tipo": "renda_fixa", "risco": "baixo",
                        "rentabilidade": "120% CDI", "liquidez": "30 dias",
                        "minimo_investimento": 100.0}}
    ctx = llm_client.build_context(perfil, df, produtos)
    assert "PERFIL DO INVESTIDOR" in ctx
    assert "RESUMO FINANCEIRO" in ctx
    assert "PRODUTOS FINANCEIROS" in ctx
    assert "INDICADORES ECONÔMICOS" in ctx
    assert "CDB" in ctx


def test_build_context_df_vazio():
    ctx = llm_client.build_context({}, pd.DataFrame(), {})
    assert "RESUMO FINANCEIRO" not in ctx
    assert "PERFIL DO INVESTIDOR" not in ctx


def test_build_context_valor_string():
    """Garante que dtype object/string não quebra a montagem do contexto."""
    df = pd.DataFrame({
        "data": ["2024-01-01"],
        "valor": ["-50.5"],
        "categoria": ["alimentacao"],
        "descricao": ["Teste"],
    })
    ctx = llm_client.build_context({}, df, {})
    assert "RESUMO FINANCEIRO" in ctx
    assert "50.50" in ctx


# ---------- fallback de indicadores ----------

def test_indicadores_fallback():
    ind = get_indicadores_fallback()
    assert ind["selic"] > 0
    assert ind["ipca"] is not None
    assert ind["_mock"] is True
