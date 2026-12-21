from dotenv import load_dotenv
load_dotenv()                                   # reads the .env file into environment variables

from google import genai
client = genai.Client()                         # finds GEMINI_API_KEY by itself
response = client.models.generate_content(model="gemini-2.5-flash", contents="Say hello in one short sentence.")
print(response.text)