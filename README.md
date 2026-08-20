# 🌤️ Sistema de Consulta de Clima

Aplicação de linha de comando em Python que consulta dados climáticos em tempo real para qualquer cidade do mundo, utilizando a API do OpenWeatherMap.

## 💡 O que o projeto faz

O usuário digita o nome de uma cidade e o programa retorna:

- Descrição do clima atual (ex: céu limpo, nublado, chuva)
- Temperatura em °C e sensação térmica
- Umidade do ar
- Suporte a múltiplas consultas em sequência, sem reiniciar o programa

## 🛠️ Tecnologias utilizadas

- Python 3
- [Requests](https://pypi.org/project/requests/) — chamadas HTTP à API
- [python-dotenv](https://pypi.org/project/python-dotenv/) — gestão segura de variáveis de ambiente
- [OpenWeatherMap API](https://openweathermap.org/api)

## ▶️ Como rodar

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/sistema-clima.git
cd sistema_clima
```

### 2. Instale as dependências

```bash
pip install requests python-dotenv
```

### 3. Configure a chave da API

Crie um arquivo `.env` na raiz do projeto:

```
API_KEY_CLIMA=sua_chave_aqui
```

> Crie sua chave gratuita em [openweathermap.org](https://openweathermap.org/api)

### 4. Execute

```bash
python main.py
```

## 📸 Exemplo de uso

```
==================================================
🌤️ BEM-VINDO AO SISTEMA DE CLIMA 🌤️
==================================================

Digite o nome da cidade (ou 'sair' para fechar): Lisboa

Buscando dados para Lisboa...

--- RELATÓRIO DO CLIMA ---
📍 Cidade: Lisboa
☁️ Clima atual: Céu limpo
🌡️ Temperatura: 22°C (Sensação de 21°C)
💧 Umidade: 60%
--------------------------
```

## 📁 Estrutura do projeto

```
sistema-clima/
├── main.py        # Código principal
├── .env           # Variáveis de ambiente (não versionado)
├── .gitignore     # Ignora o .env
└── README.md
```

> ⚠️ Nunca suba o arquivo `.env` para o GitHub. Adicione-o ao `.gitignore`.
