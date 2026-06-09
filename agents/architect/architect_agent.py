import json
from pathlib import Path

from tools.bedrock_client import bedrock_client


class ArchitectAgent:

    def __init__(self):
        self.prompt = Path(
            "agents/architect/prompt.txt"
        ).read_text()

        self.schema = Path(
            "agents/architect/output_schema.json"
        ).read_text()

    def run(self, requirement):

        final_prompt = f"""
{self.prompt}

BUSINESS REQUIREMENT:
{requirement}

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

