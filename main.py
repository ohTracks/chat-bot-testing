from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()
system_prompt = "Limit your answers to a single sentence."
user_prompt = input("Enter your question: ")

response = client.responses.create(
    input= user_prompt,
    instructions=system_prompt,
    model="gpt-6-luna"
)

print("\nBot:", response.output_text)