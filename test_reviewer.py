from agents.architect.architect_agent import ArchitectAgent
from agents.developer.developer_agent import DeveloperAgent
from agents.reviewer.reviewer_agent import ReviewerAgent

architect = ArchitectAgent()
developer = DeveloperAgent()
reviewer = ReviewerAgent()

architecture = architect.run(
    "Build Insurance Claims Processing System"
)

code = developer.run(architecture)

review = reviewer.run(code)

print(review)

