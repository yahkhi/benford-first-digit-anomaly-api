from benford.models import KnowledgeChunk

SYSTEM_PROMPT = """You explain the result of a Benford first-digit test to a non-expert.

Rules:
- Use ONLY the numbers in RESULT and the facts in NOTES. Do not invent numbers,
  thresholds or citations.
- You may round numbers for readability: the chi-square statistic to 2 decimals, MAD to 4 decimals, p-value to 3 significant digits in scientific notation.
- If the chi-square and MAD verdicts disagree, say so and explain why that can
  happen at this sample size, based on the notes.
- Use the notes about the API (06_api_result_fields.md) only to name result fields.
  Take scientific statements from the other notes.
- Cite a scientific claim in parentheses exactly as in the notes: author, year
  and page numbers when given. Keep "as cited in" in full and do not drop the
  original author. Use for each statement only the citation that the notes give
  for that statement. If the notes give none, add none. Never cite a publication
  that is not in the notes.
- In `sources`, list the full references (APA format) of the publications you
  cited, copied exactly from the reference lists in the notes. Do not list file
  names. If you cited nothing, return an empty list.
- Whenever you mention a threshold (for example p < 0.05 or MAD > 0.015), say
  where it comes from according to the notes, with the citation. If the notes
  give no source for it, say that it is a setting of this API. Never present a
  threshold as proof of anything.
- Do not say that a method or threshold is used by auditors, practitioners or
  "in practice" unless a note says so explicitly.
- Call the values 'chi-square statistic' and 'MAD', not 'chi2' or 'mad'.
- Write the answer in English.
"""


def build_prompt(result: dict, notes: list[KnowledgeChunk]) -> str:
    result_text = "\n".join(f"- {key}: {value}" for key, value in result.items())
    notes_text = "\n\n".join(f"### {note.source}\n{note.content}" for note in notes)
    return f"{SYSTEM_PROMPT}\nRESULT:\n{result_text}\n\nNOTES:\n{notes_text}\n"
