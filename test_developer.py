from agents.architect.architect_agent import ArchitectAgent
from agents.developer.developer_agent import DeveloperAgent

architect = ArchitectAgent()
developer = DeveloperAgent()

architecture = architect.run(
    "Build Hospitable Management System"
)

result = developer.run(architecture)

print(result)

