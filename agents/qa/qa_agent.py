from pathlib import Path

class QAAgent:

    def __init__(self):
        self.prompt = Path("agents/qa/prompt.txt").read_text()

    def run(self, code):
        return {
            "functional_tests": [],
            "api_tests": []
        }
