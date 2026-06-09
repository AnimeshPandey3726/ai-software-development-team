from orchestrator.workflow import run_workflow

requirement = """
Build a Leave Management System
"""

result = run_workflow(requirement)

print("\nFinal Output\n")
print(result)
