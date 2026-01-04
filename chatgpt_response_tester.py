from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

response = client.responses.create(
    model="gpt-5-nano",
    input="""Create a python program that checks
if a number is prime. Do not write any explanations, just respond with the code
itself."""
)

print(response.output_text)