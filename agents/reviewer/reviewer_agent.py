import json
from pathlib import Path

from tools.bedrock_client import bedrock_client


class ReviewerAgent:

    def __init__(self):
        self.prompt = Path(
            "agents/reviewer/prompt.txt"
        ).read_text()

        self.schema = Path(
            "agents/reviewer/output_schema.json"
        ).read_text()

    def run(self, code):

        final_prompt = f"""
{self.prompt}

GENERATED CODE STRUCTURE:
{json.dumps(code, indent=2)}

OUTPUT SCHEMA:
{self.schema}

IMPORTANT:
Return ONLY valid JSON.
Do not return markdown.
Do not explain anything.
"""

        response = bedrock_client.invoke(final_prompt)

        response = response.replace("```json", "")
        response = response.replace("```", "")
        response = response.strip()

        try:
            return json.loads(response)
        except Exception:
            return {
                "error": "Model returned invalid JSON",
                "raw_response": response
            }

