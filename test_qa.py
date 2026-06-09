from agents.architect.architect_agent import ArchitectAgent
from agents.developer.developer_agent import DeveloperAgent
from agents.qa.qa_agent import QAAgent

architect = ArchitectAgent()
developer = DeveloperAgent()
qa = QAAgent()

architecture = architect.run(
    "Build Insurance Claims Processing System"
)

code = developer.run(architecture)

tests = qa.run(code)

print(tests)

