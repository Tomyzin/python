# pip install requests== 2.31.0

print("\nImpotação e uso de um modulo de terceiros")
import requests

url = "https://www.example.com"
response = requests.get(url)
print(f"Solicitacao http para {url} retornou o status code: {response.status_code}")