import os
import tinydb

def test_tinyDbInsertAndSearch():
    os.makedirs("temporary", exist_ok=True)
    dbPath = "temporary/testDb.json"

    db = tinydb.TinyDB(dbPath, indent=4, ensure_ascii=False, encoding="utf-8")
    db.truncate()

    # Drei Records (Key-Value-Paare) einfügen
    db.insert({"key": "task1", "value": "Einkaufsliste prüfen"})
    db.insert({"key": "task2", "value": "Taschen packen"})
    db.insert({"key": "task3", "value": "Hausaufgaben kontrollieren"})

    # Einen Record anhand des Keys wieder auslesen
    recordQuery = tinydb.Query()
    searchResult = db.search(recordQuery.key == "task2")

    assert len(searchResult) == 1
    assert searchResult[0]["value"] == "Taschen packen"

    db.close()
