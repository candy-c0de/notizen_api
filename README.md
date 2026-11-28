# notizen_api
Eine Notizen API zum Speichern von Notizen via JSON

## Installation
*(Hinweis: Befehle sind für Linux ausgelegt)*

* **Python & venv:** `sudo apt update && sudo apt install python3 python3-venv` gefolgt von `python3 -m venv .venv` und `source .venv/bin/activate`
* **Bibliotheken:** `pip install fastapi pydantic uvicorn`
* **Server starten** (im Ordner von `main.py`): `uvicorn main:app --reload`

## Gebrauch
Basis-URL: `http://127.0.0.1:8000`

* `POST /schreiben` (Body: `id`, `titel`, `notiz`)
* `GET /{id}` (Notiz per ID abrufen)
* `DELETE /löschen/{id}` (Notiz per ID löschen)
* `GET /zeigen` (Alle Notizen mit ID und Titel anzeigen)

*(Vollständige Code-Blöcke und Beispiele zur `backend_test.py` entnehmen Sie bitte der ursprünglichen Dokumentation in.)*



