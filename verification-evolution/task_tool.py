# Version 1: Heavy scaffolding for earlier models
class HeavyTaskManager:
    """Injects reminders every N turns. Necessary for earlier models."""
    
    def __init__(self, reminder_interval: int = 5):
        self.tasks = []
        self.turn_count = 0
        self.reminder_interval = reminder_interval
    
    def get_context_injection(self) -> str:
        """Returns a reminder string to inject into context."""
        self.turn_count += 1
        if self.turn_count % self.reminder_interval == 0:
            pending = [t for t in self.tasks if not t["done"]]
            return (f"REMINDER: You still have {len(pending)} tasks: " + 
                    ", ".join(t["name"] for t in pending))
        return ""

# Version 2: Lightweight approach for capable models
class LightTaskManager:
    """Trusts the model to check tasks when needed."""
    
    def __init__(self):
        self.tasks = {}
    
    def list_tasks(self) -> list:
        """Agent calls this when IT decides to check status."""
        return [
            {"id": tid, "name": t["name"], "status": t["status"],
             "blocked_by": t.get("blocked_by", [])}
            for tid, t in self.tasks.items()
        ]
    
    def update_task(self, task_id: str, status: str) -> str:
        """Agent updates task status as it completes work."""
        self.tasks[task_id]["status"] = status
        return f"Task {task_id} updated to {status}"