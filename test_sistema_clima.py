from unittest.mock import Mock, patch

import pytest
import requests

from sistema_clima import ErroClima, buscar_clima, formatar_relatorio

DADOS_CLIMA = {
    "name": "Lisboa",
    "main": {"temp": 22.4, "feels_like": 21.6, "humidity": 60},
    "weather": [{"description": "céu limpo"}],
}


@patch("sistema_clima.requests.get")
def test_buscar_clima_envia_parametros_e_retorna_dados(mock_get):
    resposta = Mock(status_code=200)
    resposta.json.return_value = DADOS_CLIMA
    mock_get.return_value = resposta
    assert buscar_clima(" Lisboa ", "chave") == DADOS_CLIMA
    _, kwargs = mock_get.call_args
    assert kwargs["params"]["q"] == "Lisboa"
    assert kwargs["timeout"] == 10


@pytest.mark.parametrize(("status", "mensagem"), [(401, "chave"), (404, "não encontrada")])
@patch("sistema_clima.requests.get")
def test_buscar_clima_traduz_erros_da_api(mock_get, status, mensagem):
    mock_get.return_value = Mock(status_code=status)
    with pytest.raises(ErroClima, match=mensagem):
        buscar_clima("Lisboa", "chave")


@patch("sistema_clima.requests.get", side_effect=requests.Timeout)
def test_buscar_clima_trata_timeout(_mock_get):
    with pytest.raises(ErroClima, match="demorou demais"):
        buscar_clima("Lisboa", "chave")


def test_buscar_clima_rejeita_entrada_invalida():
    with pytest.raises(ValueError, match="cidade"):
        buscar_clima(" ", "chave")
    with pytest.raises(ValueError, match="API_KEY_CLIMA"):
        buscar_clima("Lisboa", "")


def test_formatar_relatorio():
    relatorio = formatar_relatorio(DADOS_CLIMA)
    assert "Lisboa" in relatorio
    assert "22°C" in relatorio
    assert "60%" in relatorio
