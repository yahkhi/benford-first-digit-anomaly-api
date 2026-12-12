from collections.abc import Callable

from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field

from benford.config import settings
from benford.models import KnowledgeChunk
from benford.prompts import build_prompt


class Explanation(BaseModel):
    summary: str = Field(
        description="Two or three sentences: what the result shows, which test to read first "
        "and why. Do not repeat details that belong in key_points or limitations."
    )
    key_points: list[str] = Field(
        description="3 to 4 points about the result only: what the numbers and verdicts show, "
        "where the threshold comes from, and why the tests agree or disagree. "
        "No warnings about interpretation here."
    )
    limitations: list[str] = Field(
        description="Up to 3 points, each stating one idea: limits of the thresholds and of the interpretation, "
        "such as a deviation being a signal, not proof. "
        "Skip a point if it repeats summary or key_points."
    )
    sources: list[str] = Field(
        description="Full APA references copied from the notes' reference lists, "
        "only for works cited in the answer."
    )


class ExplanationUnavailableError(Exception):
    """The LLM could not answer."""


def generate_explanation(prompt: str) -> Explanation:
    if not settings.llm_enabled:
        raise ExplanationUnavailableError("The LLM is disabled")
    if not settings.llm_model or not settings.google_api_key.get_secret_value():
        raise ExplanationUnavailableError("The LLM is not configured")
    llm = ChatGoogleGenerativeAI(
        model=settings.llm_model,
        api_key=settings.google_api_key.get_secret_value(),
        thinking_level="low",
    )
    try:
        return llm.with_structured_output(Explanation).invoke(prompt)
    except Exception as error:
        raise ExplanationUnavailableError(
            "The LLM request failed, try again later"
        ) from error


def explain(
    result: dict,
    notes: list[KnowledgeChunk],
    generate: Callable[[str], Explanation] = generate_explanation,
) -> Explanation:
    return generate(build_prompt(result, notes))
