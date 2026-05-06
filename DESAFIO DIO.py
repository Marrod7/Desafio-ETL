users = [
    {'id': 1, 'name': 'Naruto', 'news': []},
    {'id': 2, 'name': 'Hinata', 'news': []},
    {'id':3, 'name': 'Sakura','news':[]}
]

import pandas as pd

df = pd.read_csv('SDW2023.csv')
user_ids = df['UserID'].tolist()
print(user_ids)

import requests
import json

def get_user(id):
  response = requests.get(f'{sdw2023_api_url}/users/{id}')
  return response.json() if response.status_code == 200 else None

users = [user for id in user_ids if (user := get_user(id)) is not None]
print(json.dumps(users, indent=2))

[
  {
    "id": 3827,
    "name": "Luna",
    "account": {
      "id": 4062,
      "number": "02023-7",
      "agency": "0001",
      "balance": 0.0,
      "limit": 500.0
    },
    "card": {
      "id": 3719,
      "number": "**** **** **** 0423",
      "limit": 1000.0
    },
    "features": [],
    "news": [
      {
        "id": 8078,
        "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
        "description": "O Santander tem solu\u00e7\u00f5es de cr\u00e9dito sob medida pra voc\u00ea. Confira!"
      },
      {
        "id": 8079,
        "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
        "description": "Invista hoje para um futuro pr\u00f3spero! #InvistaComSabedoria"
      }
    ]
  },
  {
    "id": 3831,
    "name": "Matheus",
    "account": {
      "id": 4066,
      "number": "02023-1",
      "agency": "0001",
      "balance": 0.0,
      "limit": 500.0
    },
    "card": {
      "id": 3723,
      "number": "**** **** **** 0428",
      "limit": 1000.0
    },
    "features": [],
    "news": [
      {
        "id": 8080,
        "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
        "description": "O Santander tem solu\u00e7\u00f5es de cr\u00e9dito sob medida pra voc\u00ea. Confira!"
      },
      {
        "id": 8081,
        "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
        "description": "Invista no seu futuro, Matheus. Fa\u00e7a seu dinheiro trabalhar por voc\u00ea."
      }
    ]
  },
  {
    "id": 3832,
    "name": "Leni",
    "account": {
      "id": 4067,
      "number": "02023-5",
      "agency": "0001",
      "balance": 0.0,
      "limit": 500.0
    },
    "card": {
      "id": 3724,
      "number": "**** **** **** 0412",
      "limit": 1000.0
    },
    "features": [],
    "news": [
      {
        "id": 8082,
        "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
        "description": "O Santander tem solu\u00e7\u00f5es de cr\u00e9dito sob medida pra voc\u00ea. Confira!"
      },
      {
        "id": 8083,
        "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
        "description": "Invista hoje, colha amanh\u00e3!"
      }
    ]
  }
]

!pip install openai
import openai
openai.api_key = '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'
import openai

openai.api_key = openai_api_key

def generate_ai_news(user):
  completion = openai.ChatCompletion.create(
    model="gpt-3.5-turbo",
    messages=[
      {"role": "system", "content": "Você é um expert em marketing bancário."},
      {"role": "user", "content": f"Crie uma mensagem para {user['name']} sobre a importância dos investimentos (máximo de 100 caracteres)"}
    ]
  )
  return completion.choices[0].message.content.strip('\"')

for user in users:
  news = generate_ai_news(user)
  print(news)
  user['news'].append({"icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
      "description": news})
  
