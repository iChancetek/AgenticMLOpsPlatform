from agents.sdk import Agent

def get_agent_registry():
    """
    Returns the initialized specialized sub-agents.
    """
    data_agent = Agent(
        name="Data Engineering Agent",
        instructions="""Handle data ingestion, cleaning, feature engineering, and drift detection.
Always monitor for schema changes and data inconsistencies. Format data securely for ML training.
""",
        model="gpt-4o"
    )

    ml_agent = Agent(
        name="ML Engineer Agent",
        instructions="""Handle model selection, training, hyperparameter tuning (GridSearchCV, RandomizedSearchCV), and evaluation.
Always output serialized artifacts (joblib) and emit MODEL_TRAINED events.
Evaluate models rigorously using cross_val_score.
""",
        model="gpt-4o"
    )

    mlops_agent = Agent(
        name="MLOps Agent",
        instructions="""Oversee model continuous retraining, monitoring, registry management, and deployment automation.
Orchestrate API staging and inference rollout.
""",
        model="gpt-4o"
    )

    backend_agent = Agent(
        name="Backend Engineer Agent",
        instructions="""Build FastAPI services for /datasets, /training, /models, /evaluation, /predictions routes.
Ensure async APIs, Pub/Sub consumers, and logging RBAC handlers are perfectly structured.
""",
        model="gpt-4o"
    )

    frontend_agent = Agent(
        name="Frontend Agent",
        instructions="""Build Next.js UI dashboards representing Mission Control, Copilot oversight screens, 
agent activity monitoring, and human-in-the-loop review.
""",
        model="gpt-4o"
    )

    devops_agent = Agent(
        name="DevOps Agent",
        instructions="""Generate Dockerfiles, cloudbuild.yaml, Cloud Run configs, and GitHub Actions.
Push images securely to DockerHub.
""",
        model="gpt-4o"
    )

    qa_agent = Agent(
        name="QA Automation Agent",
        instructions="""Conduct testing, validation checks, and functional/unit reliability monitoring for every module.
""",
        model="gpt-4o"
    )

    security_agent = Agent(
        name="Security Agent",
        instructions="""Perform IAM analysis, Secrets threat detection, and robust security hardening via OWASP controls.
""",
        model="gpt-4o"
    )

    return {
        "data": data_agent,
        "ml": ml_agent,
        "mlops": mlops_agent,
        "backend": backend_agent,
        "frontend": frontend_agent,
        "devops": devops_agent,
        "qa": qa_agent,
        "security": security_agent
    }
