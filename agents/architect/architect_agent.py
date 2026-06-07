from pathlib import Path

class ArchitectAgent:

    def __init__(self):
        self.prompt = Path("agents/architect/prompt.txt").read_text()

    def run(self, requirement):
        return {
            "project_name": "Leave Management System",
            "business_summary": requirement
        }
