from pathlib import Path

class DeveloperAgent:

    def __init__(self):
        self.prompt = Path("agents/developer/prompt.txt").read_text()

    def run(self, architecture):
        return {
            "project_structure": [
                "controller",
                "service",
                "repository",
                "entity"
            ]
        }
