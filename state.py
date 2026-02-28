from typing import TypedDict, List

class HRState(TypedDict):
    messages: List[dict]
    name: str
    phone: str
    skills: list
    experience_years: float
    finished: bool