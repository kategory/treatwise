import task
import dbTask

def test_dbTaskCrudOperations():
    persistence = dbTask.DBTask("temporary/testTasksDb.json")
    persistence.clear()

    # 1. Schreiben (Insert)
    firstTask = task.Task("2026-04-16", "Einkaufsliste prüfen", "Offen", 10)
    secondTask = task.Task("2026-04-16", "Taschen packen", "Fertig", 15)
    thirdTask = task.Task("2026-04-17", "Hausaufgaben kontrollieren", "Offen", 5)

    firstId = persistence.insert(firstTask)
    persistence.insert(secondTask)
    persistence.insert(thirdTask)

    assert len(persistence.findAll()) == 3

    # 2. Finden (Find)
    foundTask = persistence.findByText("Einkaufsliste prüfen")
    assert foundTask is not None
    assert foundTask.docId == firstId
    assert foundTask.date == "2026-04-16"
    assert foundTask.text == "Einkaufsliste prüfen"
    assert foundTask.status == "Offen"
    assert foundTask.reward == 10

    # 3. Updaten (Update)
    foundTask.status = "Fertig"
    foundTask.reward = 25
    persistence.update(foundTask)

    updatedTask = persistence.findById(firstId)
    assert updatedTask is not None
    assert updatedTask.status == "Fertig"
    assert updatedTask.reward == 25

    # 4. Löschen (Delete)
    persistence.delete(updatedTask)
    assert persistence.findById(firstId) is None
    assert persistence.findByText("Einkaufsliste prüfen") is None
    assert len(persistence.findAll()) == 2

    persistence.close()
