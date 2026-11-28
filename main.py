from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
import json


try:
    with open("datenbank.json", "r") as datei:
        rohdaten = json.load(datei)
        speicher_notizen = {}
        for id_text, notiz in rohdaten.items():
            speicher_notizen[int(id_text)] = notiz
except FileNotFoundError:
    speicher_notizen = {}


app = FastAPI()

class Entwurf(BaseModel):
    id: int
    titel: str
    notiz: str

@app.get("/")
def startseite():
    return FileResponse("index.html")

@app.get("/notizen/zeigen")
def zeigen():
    eintrag = []
    for item in speicher_notizen.values():
        eintrag.append({"id": item["id"], "titel": item["Titel"]})
    return eintrag
    

@app.post("/notizen/schreiben")
def schreiben(daten: Entwurf):
    speicher_notizen[daten.id] = {"id": daten.id, "Titel": daten.titel, "Notiz": daten.notiz}
    with open("datenbank.json", "w") as datei:
            json.dump(speicher_notizen, datei)
    return {"status": "wurde gespeichert"}

@app.get("/notizen/{notiz_id}")
def suchen(notiz_id: int):
    if notiz_id in speicher_notizen:
        return speicher_notizen[notiz_id]

@app.delete("/notizen/löschen/{del_id}")
def löschen(del_id: int):
    if del_id in speicher_notizen:
        del speicher_notizen[del_id]
        with open("datenbank.json", "w") as datei:
                json.dump(speicher_notizen, datei)
        return {"status": f"id {del_id} gelöscht"}
    return{"status": f"id {del_id} nicht gefunden"}




