import requests

url = "https://www.seace.gob.pe/"

r = requests.get(url)

print(r.status_code)
print(r.text[:500])