from pathlib import Path
from dotenv import load_dotenv
from google import genai
from runner import run_tests
import time

load_dotenv()

def propose_fix(log, file="demo/calculator.py"):
    code = Path(file).read_text()
    prompt = ("Fix the bug. Reply with only the full corrected file.\n\n"
              f"CODE:\n{code}\nTEST LOG:\n{log}")
    client = genai.Client(http_options={"timeout": 60000})  # 60 seconds
    for wait in (10, 30, 60, None):
        try:
            r = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
            break
        except Exception as e:
            print(f"Gemini error: {type(e).__name__}: {str(e)[:150]}")
            if wait is None or "429" in str(e):
                raise
            time.sleep(wait)
    text = r.text.strip().removeprefix("```python").removeprefix("```")
    return text.removesuffix("```").strip() + "\n"

if __name__ == "__main__":
    passed, log = run_tests()
    print("Nothing to fix" if passed else propose_fix(log))