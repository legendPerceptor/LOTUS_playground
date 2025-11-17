import pandas as pd
import lotus
from lotus.models import LM
from typing import Any, cast

lm = LM(model="gpt-4.1-nano")
lotus.settings.configure(lm=lm)

# Some toy data
df = pd.DataFrame([
    {
        "task": "Write LOTUS demo",
        "description": "Create a detailed example showing how to use semantic operators.",
    },
    {
        "task": "Fix production bug",
        "description": "Critical outage affecting payment processing in EU region.",
    },
    {
        "task": "Refactor legacy module",
        "description": "Improve code quality and add tests for an old but stable component.",
    },
    {
        "task": "Update documentation",
        "description": "Polish README and add more quickstart examples for new users.",
    },
])

# Ask LOTUS (via the LLM) to rank rows by urgency + impact, using the `description` column
top_3_urgent = cast(Any, df).sem_topk(
    "Which {description} describes the most urgent and impactful work?",
    K=3,
)

print(top_3_urgent[["task", "description"]])

df2 = pd.DataFrame([
    {
        "owner": "Alice",
        "task": "Debug ML pipeline",
        "description": "Investigate frequent training failures on the new GPU cluster.",
    },
    {
        "owner": "Alice",
        "task": "Write design doc",
        "description": "Draft a proposal for the new evaluation framework next quarter.",
    },
    {
        "owner": "Bob",
        "task": "Customer escalation",
        "description": "Handle an urgent escalation from a key enterprise customer.",
    },
    {
        "owner": "Bob",
        "task": "Internal brown bag",
        "description": "Prepare a casual internal talk about recent research findings.",
    },
])

# For each owner, find their single most urgent task
top_1_per_owner = cast(Any, df2).sem_topk(
    "Which {description} is the most urgent and business-critical?",
    K=1,
    group_by=["owner"],   # group by owner, rank within each group
)

print(top_1_per_owner[["owner", "task", "description"]])

