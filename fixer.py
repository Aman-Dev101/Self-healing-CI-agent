from pathlib import Path
from dotenv import load_dotenv
from google import genai
from runner import run_tests

load_dotenv()

def propose_fix(log, file="demo/calculator.py"):
    code = Path(file).read_text()
    prompt = ("Fix the bug. Reply with only the full corrected file.\n\n"
              f"CODE:\n{code}\nTEST LOG:\n{log}")
    client = genai.Client()
    r = client.models.generate_content(model="gemini-3.8-flash", contents=prompt)
    text = r.text.strip().removeprefix("```python").removeprefix("```")
    return text.removesuffix("```").strip() + "\n"

if __name__ == "__main__":
    passed, log = run_tests()
    print("Nothing to fix" if passed else propose_fix(log))