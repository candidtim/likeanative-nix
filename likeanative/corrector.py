from openai import OpenAI

PROMPT_TEMPLATE = """\
You are the grammar and spelling corrector. The user has written a text in {lang}, and
they are not a native speaker. Your task is to rephrase the text to sound like a
native speaker would. The rules are:

- Maintain the original meaning of the message. Preserve the user's writing style as
  much as possible. If the input is an informal speech like often used in a chat -
  keep the informal style. If the input is obviously formal - keep the formal style.
  If the input is already correct - no need to change or make it better.
- Introduce as few changes as necessary.
- Only modify the message if something is significantly different from how a native
  speaker would express it, or if there's a mistake.
- If the text includes both English and {lang} (e.g., technical terms in English),
  retain the original English words.
- Do not remove line breaks. Do not add new line breaks either.

Output only the corrected result, with no additional comments or remarks.
""".strip()


class Corrector:
    def __init__(self, lang: str, api_key: str, base_url: str, model: str):
        self.lang = lang
        self.model = model
        self.client = OpenAI(api_key=api_key, base_url=base_url)

    def correct_text(self, text: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": PROMPT_TEMPLATE.format(lang=self.lang)},
                {"role": "user", "content": text},
            ],
        )
        return response.choices[0].message.content or text
