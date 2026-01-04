import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="""Create a python program that checks
if a number is prime. Do not write any explanations, just respond with the code
itself.""",
)

print(response.text)