from collections.abc import Callable

from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field

from benford.config import settings
from benford.models import KnowledgeChunk
from benford.prompts import build_prompt


class Explanation(BaseModel):
    summary: str = Field(description="Two or three sentences with the main conclusion.")
    key_points: list[str] = Field(description="Short points explaining the result.")
    caveats: list[str] = Field(
        description="Limitations the reader should keep in mind."
    )
    sources: list[str] = Field(
        description="Full APA references of the publications cited, copied from the notes."
    )


def generate_explanation(prompt: str) -> Explanation:
    llm = ChatGoogleGenerativeAI(
        model=settings.llm_model,
        api_key=settings.google_api_key.get_secret_value(),
        thinking_level="low",
    )
    return llm.with_structured_output(Explanation).invoke(prompt)


def explain(
    result: dict,
    notes: list[KnowledgeChunk],
    generate: Callable[[str], Explanation] = generate_explanation,
) -> Explanation:
    return generate(build_prompt(result, notes))
