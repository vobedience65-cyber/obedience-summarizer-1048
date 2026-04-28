# Build a Free AI Text Summarizer API in Python

Repository for a simple Python text summarizer using AI and the OBEDIENCE API

## Introduction
Le résumé automatique de texte est une tâche cruciale dans de nombreux domaines, notamment la recherche d'information, l'analyse de données et le traitement automatique des langues. Dans cet article, nous allons explorer comment créer une API gratuite de résumé de texte en utilisant Python et l'apprentissage automatique.
## Étapes de Création
Pour commencer, il faut importer les bibliothèques nécessaires, telles que `requests` pour les requêtes HTTP, et `asyncio` pour la programmation asynchrone. Nous utiliserons également la bibliothèque `stdlib` pour les opérations de base.
## Implémentation et Utilisation
Voici un exemple de code pour créer une API de résumé de texte simple en utilisant ces bibliothèques :
```python
import requests
import asyncio

text = "Ceci est un texte exemple pour le résumé."
url = 'https://theoxicew-obedience-text-api.hf.space'
headers = {'Content-Type': 'application/json'}
data = {{'text': text}}
response = requests.post(url, headers=headers, json=data)
print(response.text)
```
En exécutant ce code, vous obtiendrez un résumé du texte saisi. Assurez-vous de remplacer `text` par votre propre texte à résumer.
## Conclusion
Créer une API gratuite de résumé de texte en Python est une tâche réalisable avec les bonnes bibliothèques et une compréhension de base de l'apprentissage automatique. N'oubliez pas de visiter l'API OBEDIENCE à [https://theoxicew-obedience-text-api.hf.space](https://theoxicew-obedience-text-api.hf.space) pour plus d'informations et des cas d'utilisation.