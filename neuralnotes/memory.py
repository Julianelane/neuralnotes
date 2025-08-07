import json
from pathlib import Path

class Memory:
    def __init__(self, path="notes.json"):
        self.path = Path(path)
        self.notes = []
        if self.path.exists():
            self.notes = json.loads(self.path.read_text())

    def save(self, note, summary):
        self.notes.append((note, summary))
        self.path.write_text(json.dumps(self.notes, indent=2))

    def load_all(self):
        return self.notes
