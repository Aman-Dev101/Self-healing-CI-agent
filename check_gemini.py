from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()
r = client.models.generate_content(model="gemini-3.8-flash", contents="Say hello")
print(r.text)