import requests

url_post = "http://127.0.0.1:8000/notizen/schreiben"
notiz = {
    "id" : 1,
    "titel" : "Einkaufen",
    "notiz" : "Bananen und Melonen"
}

response = requests.post(url_post, json=notiz)
print(response.json())

url_id = "http://127.0.0.1:8000/notizen/1"
read = requests.get(url_id)
print(read.text)

def zeigen():
    url_zeigen = "http://127.0.0.1:8000/notizen/zeigen"
    zeigen = requests.get(url_zeigen)
    print(zeigen.text)

url_del = "http://127.0.0.1:8000/notizen/löschen/1"
löschen = requests.delete(url_del)
print(löschen.text)

