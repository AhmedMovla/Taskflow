from datetime import datetime

class Task:
    def __init__(self, title, description=None, assignee=None, priority='Medium', status='Open', created_at=None,id=None):
        self.title = title
        self.description = description
        self.assignee = assignee
        self.priority = priority
        self.status = status
        self.id = id
        self.created_at = created_at or datetime.now().isoformat()

