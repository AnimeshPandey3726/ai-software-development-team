import json
import boto3


class BedrockClient:

    def __init__(
        self,
        region_name="us-east-1",
        model_id="amazon.nova-lite-v1:0"
    ):
        self.model_id = model_id

        self.client = boto3.client(
            service_name="bedrock-runtime",
            region_name=region_name
        )

    def invoke(self, prompt: str) -> str:

        response = self.client.converse(
            modelId=self.model_id,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "text": prompt
                        }
                    ]
                }
            ]
        )

        return response["output"]["message"]["content"][0]["text"]


bedrock_client = BedrockClient()
