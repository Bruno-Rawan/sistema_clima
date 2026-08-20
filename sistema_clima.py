import requests
from typing import Dict, Optional
import os
from dotenv import load_dotenv

def buscar_clima(cidade: str, api_key: str) -> Optional[Dict]:
    """
    faz a requisação para a Api de clima e retorna os dados brutos.

    """
    # Url ficticia por enquanto
    url = f"http://api.openweathermap.org/data/2.5/weather?q={cidade}&appid={api_key}&units=metric&lang=pt_br"

    try:
        # Vai ate o site
        resposta = requests.get(url)

        # verifica se o pacote chegou certinho (status 200)
        if resposta.status_code == 200:
            return resposta.json()  # Muda o texto do site pra dicionario
        else:
            print(f"Erro na requisação! Código: {resposta.status_code}")
            return None

    except Exception as erro:
        print(f"Falha na conexão com a internet: {erro}")
        return None


# bloco principal de execução
if __name__ == "__main__":
    load_dotenv()
    # Agora pegamos a chave de forma segura!
    MINHA_CHAVE = os.getenv("API_KEY_CLIMA")

    print("=" * 50)
    print("🌤️ BEM-VINDO AO SISTEMA DE CLIMA 🌤️")
    print("=" * 50)
    
    while True:
        cidade_usuario = input("\nDigite o nome da cidade (ou 'sair' para fechar): ")
        
        if cidade_usuario.lower() == 'sair':
            print("Fechando o programa... Até logo!")
            break
        
        print(f"Buscando dados para {cidade_usuario}...")
        dados_recebidos = buscar_clima(cidade_usuario, MINHA_CHAVE)

        if dados_recebidos:
            # Organização dos dados
            temperatura = dados_recebidos["main"]["temp"]
            humidade = dados_recebidos["main"]["humidity"]
            descricao = dados_recebidos["weather"][0]["description"]
            sensacao = dados_recebidos["main"]["feels_like"]

            # Entrega dos dos dados
            print("\n--- RELATÓRIO DO CLIMA ---")
            print(f"📍 Cidade: {cidade_usuario.title()}")
            print(f"☁️ Clima atual: {descricao.capitalize()}")
            print(f"🌡️ Temperatura: {temperatura:.0f}°C (Sensação de {sensacao:.0f}°C)")
            print(f"💧 Umidade: {humidade}%")
            print("-" * 26)