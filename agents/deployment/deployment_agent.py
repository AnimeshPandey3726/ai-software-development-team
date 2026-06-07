from pathlib import Path

class DeploymentAgent:

    def __init__(self):
        self.prompt = Path("agents/deployment/prompt.txt").read_text()

    def run(self, code):
        return {
            "dockerfile": "",
            "terraform": []
        }
