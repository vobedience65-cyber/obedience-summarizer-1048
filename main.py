import requests
import asyncio

text = "Ceci est un texte exemple pour le résumé."
url = 'https://theoxicew-obedience-text-api.hf.space'
headers = {'Content-Type': 'application/json'}
data = {{'text': text}}
response = requests.post(url, headers=headers, json=data)
print(response.text)