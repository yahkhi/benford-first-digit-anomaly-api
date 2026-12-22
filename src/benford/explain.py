import logging
from collections.abc import Callable

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_google_genai.chat_models import (
    GoogleAPIError,
    GoogleAuthenticationError,
    GoogleConnectionError,
    GoogleInvalidRequestError,
    GoogleModelNotFoundError,
    GooglePermissionDeniedError,
    GoogleRateLimitError,
    GoogleTimeoutError,
)
from pydantic import BaseModel, Field

from benford.config import settings
from benford.models import KnowledgeChunk
from benford.prompts import build_prompt

logger = logging.getLogger(__name__)


class Explanation(BaseModel):
    summary: str = Field(
        description="Two or three sentences: what each test says about the result "
        "(conformity or nonconformity) and which test to read first. "
        "Do not give numbers, n or the reason for the recommendation."
    )
    key_points: list[str] = Field(
        description="Up to 4 points about the result only, each stating a different idea: "
        "the numbers and verdicts for both tests; "
        "why the recommended test is recommended, giving the reason from the notes, "
        "not only that n is below or above 1000, and saying that the cutoff of 1000 "
        "is a design choice of this project based on its own simulation; "
        "and, only if the tests disagree, why. "
        "Do not discuss the MAD threshold or the significance level here. "
        "No warnings about interpretation here. "
        "Skip a point if it repeats summary or an earlier point."
    )
    limitations: list[str] = Field(
        description="Up to 3 points, each stating a different idea. "
        "The first point is about the threshold of the MAD test "
        "if MAD is recommended, or about the significance level of the chi-square test "
        "if chi-square is recommended; it says where the threshold or level comes from "
        "and what its limitations are. "
        "If MAD is recommended, a second point covers how its threshold depends on n "
        "and what follows from it for this sample size. "
        "The last point is always a limit of the interpretation that matches "
        "verdict_recommended in RESULT: if it is nonconformity, "
        "nonconformity is a signal, not proof; if it is conformity, "
        "conformity does not prove that the data were not manipulated. "
        "Skip a point if it repeats summary or key_points."
    )
    sources: list[str] = Field(
        description="Full APA references copied from the notes' reference lists, "
        "only for works cited in the answer."
    )


class ExplanationUnavailableError(Exception):
    """The LLM could not answer."""

    def __init__(self, message: str, status_code: int = 503):
        super().__init__(message)
        self.status_code = status_code


def generate_explanation(prompt: str) -> Explanation:
    if not settings.llm_enabled:
        raise ExplanationUnavailableError("The LLM is disabled")
    if not settings.llm_model or not settings.google_api_key.get_secret_value():
        raise ExplanationUnavailableError("The LLM is not configured")
    llm = ChatGoogleGenerativeAI(
        model=settings.llm_model,
        api_key=settings.google_api_key.get_secret_value(),
        thinking_level=settings.llm_thinking_level,
        timeout=settings.llm_timeout,
        max_retries=settings.llm_max_retries,
    )
    try:
        return llm.with_structured_output(Explanation).invoke(prompt)
    except GoogleRateLimitError as error:
        logger.exception("Gemini rate limit reached")
        raise ExplanationUnavailableError(
            "The LLM usage limit has been reached, try again later. "
            "For more information, check Google AI Studio",
            429,
        ) from error
    except GoogleTimeoutError as error:
        logger.exception("Gemini request timed out")
        raise ExplanationUnavailableError(
            "The LLM did not respond in time, try again later", 504
        ) from error
    except GoogleConnectionError as error:
        logger.exception("Gemini connection failed")
        raise ExplanationUnavailableError(
            "The API could not connect to the LLM, try again later", 503
        ) from error
    except GoogleAPIError as error:
        logger.exception("Gemini server error")
        raise ExplanationUnavailableError(
            "The LLM is temporarily unavailable, try again later. "
            "For more information, check Google AI Studio",
            503,
        ) from error
    except (GoogleAuthenticationError, GooglePermissionDeniedError) as error:
        logger.exception("Gemini rejected the API key")
        raise ExplanationUnavailableError(
            "The LLM rejected the API key, check GOOGLE_API_KEY", 500
        ) from error
    except GoogleModelNotFoundError as error:
        logger.exception("Gemini model not found")
        raise ExplanationUnavailableError(
            "The LLM model was not found, check LLM_MODEL", 500
        ) from error
    except GoogleInvalidRequestError as error:
        logger.exception("Gemini rejected the request")
        if "API_KEY_INVALID" in str(error):
            message = "The LLM rejected the API key, check GOOGLE_API_KEY"
        else:
            message = "The LLM rejected the request, check LLM_MODEL"
        raise ExplanationUnavailableError(message, 500) from error
    except Exception as error:
        logger.exception("Gemini request failed")
        raise ExplanationUnavailableError(
            "The LLM request failed, try again later"
        ) from error


def explain(
    result: dict,
    notes: list[KnowledgeChunk],
    generate: Callable[[str], Explanation] = generate_explanation,
) -> Explanation:
    return generate(build_prompt(result, notes))
