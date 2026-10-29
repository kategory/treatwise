import os
import tinydb
import task


class DBTask:
    def __init__(self, dbPath="temporary/tasksDb.json"):
        directory = os.path.dirname(dbPath)
        if directory:
            os.makedirs(directory, exist_ok=True)
        self.dbPath = dbPath
        self.db = tinydb.TinyDB(dbPath, indent=4, ensure_ascii=False, encoding="utf-8")

    def _toDict(self, taskObj):
        return {
            "date": taskObj.date,
            "text": taskObj.text,
            "status": taskObj.status,
            "reward": taskObj.reward
        }

    def _fromDoc(self, doc):
        taskObj = task.Task(
            doc["date"],
            doc["text"],
            doc["status"],
            doc["reward"]
        )
        taskObj.docId = doc.doc_id
        return taskObj

    def insert(self, taskObj):
        docId = self.db.insert(self._toDict(taskObj))
        taskObj.docId = docId
        return docId

    def findById(self, docId):
        doc = self.db.get(doc_id=docId)
        if doc is None:
            return None
        return self._fromDoc(doc)

    def findByText(self, text):
        taskQuery = tinydb.Query()
        foundDocs = self.db.search(taskQuery.text == text)
        if not foundDocs:
            return None
        return self._fromDoc(foundDocs[0])

    def findAll(self):
        return [self._fromDoc(doc) for doc in self.db.all()]

    def update(self, taskObj):
        docId = getattr(taskObj, "docId", None)
        if docId is not None:
            self.db.update(self._toDict(taskObj), doc_ids=[docId])
        else:
            taskQuery = tinydb.Query()
            self.db.update(self._toDict(taskObj), taskQuery.text == taskObj.text)

    def delete(self, taskObj):
        docId = getattr(taskObj, "docId", None)
        if docId is not None:
            self.db.remove(doc_ids=[docId])
        else:
            taskQuery = tinydb.Query()
            self.db.remove(taskQuery.text == taskObj.text)

    def clear(self):
        self.db.truncate()

    def close(self):
        self.db.close()
