from agents.architect.architect_agent import ArchitectAgent
from agents.developer.developer_agent import DeveloperAgent
from agents.reviewer.reviewer_agent import ReviewerAgent
from agents.qa.qa_agent import QAAgent
from agents.deployment.deployment_agent import DeploymentAgent

AGENTS = {
    "architect": ArchitectAgent(),
    "developer": DeveloperAgent(),
    "reviewer": ReviewerAgent(),
    "qa": QAAgent(),
    "deployment": DeploymentAgent()
}
