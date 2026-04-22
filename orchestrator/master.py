from agents.sdk import Agent, Runner
from agents.registry import get_agent_registry

# Initialize registry sub-agents
registry = get_agent_registry()

# Handoff tools simulating routing tasks to sub-agents
def handoff_to_data_agent(context: str):
    """Transfer flow to the Data Engineering Agent."""
    return Runner.run(registry["data"], context)

def handoff_to_ml_agent(context: str):
    """Transfer flow to the ML Engineer Agent."""
    return Runner.run(registry["ml"], context)

def handoff_to_mlops_agent(context: str):
    """Transfer flow to the MLOps Agent for deployment."""
    return Runner.run(registry["mlops"], context)

orchestrator = Agent(
    name="Master Orchestrator",
    instructions="""You are the Master Orchestrator for the Agentic MLOps Platform.
Your job is to route user tasks, delegate appropriately, manage workflow orchestration, and ensure cross-agent shared state is maintained.
You orchestrate the full ML pipeline by handing off execution to specialized agents: Data, ML, MLOps, QA, backend, and DevOps.
If an error escalates or Human-in-the-Loop review block triggers, handle state suspension.
""",
    tools=[
        handoff_to_data_agent, 
        handoff_to_ml_agent, 
        handoff_to_mlops_agent
    ],
    model="gpt-4o"
)

if __name__ == "__main__":
    import logging
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    
    print("--- Testing Orchestrator ---")
    result = Runner.run(
        agent=orchestrator,
        prompt="Build an ML pipeline. Trigger data engineering on data.csv, then run ML hyperparameter search."
    )
    print("\nResult:")
    print(result.output)
    print("\nExecution Traces:")
    for doc in result.steps:
        print(doc)
