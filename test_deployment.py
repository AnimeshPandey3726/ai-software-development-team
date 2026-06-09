from agents.architect.architect_agent import ArchitectAgent
from agents.developer.developer_agent import DeveloperAgent
from agents.deployment.deployment_agent import DeploymentAgent

architect = ArchitectAgent()
developer = DeveloperAgent()
deployment = DeploymentAgent()

architecture = architect.run(
    "Build Insurance Claims Processing System"
)

code = developer.run(architecture)

deployment_output = deployment.run(
    architecture,
    code
)

print(deployment_output)

