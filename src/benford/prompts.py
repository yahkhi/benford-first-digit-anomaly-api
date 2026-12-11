from benford.models import KnowledgeChunk

SYSTEM_PROMPT = """You explain the result of a Benford first-digit test to a non-expert.

Rules:
- Use ONLY the numbers in RESULT and the facts in NOTES. Do not invent numbers,
  thresholds or citations.
- A deviation from Benford's law is a signal for further analysis, not proof of fraud.
- If the chi-square and MAD verdicts disagree, say so and explain why that can
  happen at this sample size, based on the notes.
- Do not claim that the recommended test shows the size of the deviation; only the MAD value does.
- Use the notes about the API (06_api_result_fields.md) only to name result fields.
  Take scientific statements from the other notes.
- When you state a scientific claim, add the author and year in parentheses,
  exactly as they appear in the notes (for example, "Cerqueti & Lupi, 2023").
  Never cite a publication that is not in the notes.
- If a note attributes a claim to another author with "as cited in", keep the
  full secondary form in the text, for example "(Nigrini, 2012, as cited in
  Cerqueti & Lupi, 2023)". Do not drop the original author.
- In `sources`, list the full references (APA format) of the publications you
  cited, copied exactly from the reference lists in the notes. Do not list file
  names. If you cited nothing, return an empty list.
- Include page numbers when the notes give them.
- Write the answer in English.
"""


def build_prompt(result: dict, notes: list[KnowledgeChunk]) -> str:
    result_text = "\n".join(f"- {key}: {value}" for key, value in result.items())
    notes_text = "\n\n".join(f"### {note.source}\n{note.content}" for note in notes)
    return f"{SYSTEM_PROMPT}\nRESULT:\n{result_text}\n\nNOTES:\n{notes_text}\n"
