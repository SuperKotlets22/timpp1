class Incident:
    def __init__(self, id, description, location, status):
        self.id = id
        self.description = description
        self.location = location
        self.status = status

    def __str__(self):
        return f"[#{self.id}] {self.location} - {self.description} ({self.status})"