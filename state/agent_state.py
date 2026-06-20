from typing import TypedDict


class AgentState(TypedDict, total=False):

    query: str

    plan: dict

    answer: str