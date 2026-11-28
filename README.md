## notizen_api
Eine Notizen API zum speichern von Notizen via JSON

# Instalation

Achtung: Die befehle sind alle auf Linux ausgelegt.

python3 muss installiert sein:
```sudo apt update && sudo apt install python3```

venv installieren und aktivieren:
```python3 -m venv .venv```
```source .venv/bin/activate```

Folgende Biblioteken müssen installiert sein:
```pip install fastapi pydantic uvicorn```

uvicorn aktivieren (im gleichem File wo sich main.py befindet):
```uvicorn main:app --reload```

# Gebrauch

bei der url: http://127.0.0.1:8000/notizen

POST /schreiben (Notizen schreiben, body: id, titel und notiz)

GET /{id} (Notiz per id abrufen)

DELETE /löschen/{id} (Notiz via id löschen)

GET /zeigen (alle Notizen Id und Titel werden angezeigt)

Beispiel zur Verwendung in der backend_test.py Datei










