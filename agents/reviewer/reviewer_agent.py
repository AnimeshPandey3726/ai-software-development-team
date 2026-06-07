from pathlib import Path

class ReviewerAgent:

    def __init__(self):
        self.prompt = Path("agents/reviewer/prompt.txt").read_text()

    def run(self, code):
        return {
            "critical_issues": [],
            "recommendations": []
        }
