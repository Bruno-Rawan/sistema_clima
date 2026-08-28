"""Cliente de linha de comando para consultar o clima atual."""

from __future__ import annotations

import os
import sys
from typing import Any

import requests
from dotenv import load_dotenv

API_URL = "https://api.openweathermap.org/data/2.5/weather"
TIMEOUT_SEGUNDOS = 10


class ErroClima(RuntimeError):
    """Erro esperado durante uma consulta ao serviço de clima."""


def buscar_clima(cidade: str, api_key: str) -> dict[str, Any]:
    """Consulta o OpenWeatherMap e retorna os dados da cidade."""
    cidade = cidade.strip()
    if not cidade:
        raise ValueError("Informe o nome de uma cidade.")
    if not api_key:
        raise ValueError("A variável API_KEY_CLIMA não foi configurada.")

    parametros = {"q": cidade, "appid": api_key, "units": "metric", "lang": "pt_br"}
    try:
        resposta = requests.get(API_URL, params=parametros, timeout=TIMEOUT_SEGUNDOS)
    except requests.Timeout as erro:
        raise ErroClima("A consulta demorou demais. Tente novamente.") from erro
    except requests.RequestException as erro:
        raise ErroClima("Não foi possível conectar ao serviço de clima.") from erro

    if resposta.status_code == 401:
        raise ErroClima("A chave da API é inválida ou ainda não foi ativada.")
    if resposta.status_code == 404:
        raise ErroClima(f"Cidade não encontrada: {cidade}.")

    try:
        resposta.raise_for_status()
        dados = resposta.json()
    except requests.RequestException as erro:
        raise ErroClima(f"O serviço retornou o erro HTTP {resposta.status_code}.") from erro
    except ValueError as erro:
        raise ErroClima("O serviço retornou uma resposta inválida.") from erro

    if not isinstance(dados, dict) or "main" not in dados or not dados.get("weather"):
        raise ErroClima("Os dados recebidos estão incompletos.")
    return dados


def formatar_relatorio(dados: dict[str, Any]) -> str:
    """Transforma a resposta da API em um relatório legível."""
    principal = dados["main"]
    descricao = dados["weather"][0]["description"]
    cidade = dados.get("name", "Cidade consultada")
    return "\n".join(
        (
            "\n--- RELATÓRIO DO CLIMA ---",
            f"📍 Cidade: {cidade}",
            f"☁️ Clima atual: {descricao.capitalize()}",
            f"🌡️ Temperatura: {principal['temp']:.0f}°C "
            f"(Sensação de {principal['feels_like']:.0f}°C)",
            f"💧 Umidade: {principal['humidity']}%",
            "-" * 26,
        )
    )


def main() -> None:
    """Executa a interface interativa do programa."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    load_dotenv()
    api_key = os.getenv("API_KEY_CLIMA", "").strip()
    print("=" * 50)
    print("🌤️ BEM-VINDO AO SISTEMA DE CLIMA 🌤️")
    print("=" * 50)

    if not api_key:
        print("Erro: configure API_KEY_CLIMA no arquivo .env antes de executar.")
        return

    while True:
        cidade = input("\nDigite o nome da cidade (ou 'sair' para fechar): ").strip()
        if cidade.casefold() == "sair":
            print("Fechando o programa... Até logo!")
            break
        if not cidade:
            print("Informe o nome de uma cidade.")
            continue

        print(f"Buscando dados para {cidade}...")
        try:
            print(formatar_relatorio(buscar_clima(cidade, api_key)))
        except (ValueError, ErroClima) as erro:
            print(f"Erro: {erro}")


if __name__ == "__main__":
    main()
