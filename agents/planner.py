import json

from config import planner_llm
from prompts.planner_prompt import PLANNER_PROMPT


def planner_node(state):

    prompt = PLANNER_PROMPT.format(
        query=state["query"]
    )

    response = planner_llm.invoke(
        prompt
    )

    print("\n===== PLAN RAW =====")
    print(repr(response.content))

    print("\n===== PLAN METADATA =====")
    print(response.response_metadata)

    try:

        plan = json.loads(
            response.content
        )

    except Exception as e:

        print("\n===== PLAN PARSE ERROR =====")
        print(e)

        plan = {
            "steps": []
        }

    return {
        "plan": plan
    }