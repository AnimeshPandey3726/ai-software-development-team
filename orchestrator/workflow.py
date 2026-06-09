from orchestrator.agent_registry import AGENTS

def run_workflow(requirement):

    print("Running Architect Agent...")
    architecture = AGENTS["architect"].run(requirement)

    print("Running Developer Agent...")
    code = AGENTS["developer"].run(architecture)

    print("Running Reviewer Agent...")
    review = AGENTS["reviewer"].run(code)

    print("Running QA Agent...")
    tests = AGENTS["qa"].run(code)

    print("Running Deployment Agent...")
    deployment = AGENTS["deployment"].run(architecture,code)

    return {
        "architecture": architecture,
        "code": code,
        "review": review,
        "tests": tests,
        "deployment": deployment
    }
