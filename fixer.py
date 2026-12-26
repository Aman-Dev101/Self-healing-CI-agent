import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from runner import run_tests

load_dotenv()

def ask(prompt):
    client = genai.Client(http_options={"timeout": 60000})
    for wait in (10, 30, 60, None):
        try:
            r = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
            return r.text.strip()
        except Exception as e:
            print(f"Gemini error: {type(e).__name__}: {str(e)[:150]}")
            if wait is None or "429" in str(e):
                raise
            time.sleep(wait)

def propose_fix(log, file="demo/calculator.py"):
    code = Path(file).read_text()
    text = ask("Fix the bug. Reply with only the full corrected file.\n\n"
               f"CODE:\n{code}\nTEST LOG:\n{log}")
    text = text.removeprefix("```python").removeprefix("```")
    return text.removesuffix("```").strip() + "\n"