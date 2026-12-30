from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key = os.getenv("OPENAI_API_KEY"))
system_prompt = "Recieve a word and find 5 REAL common words that rhyme with the prompted word, and 5 REAL uncommon words that rhyme with the prompted word. If can't find all 10 words, return the most you can"
user_prompt = input("Enter a word: ")

response = client.responses.create(
    input= user_prompt,    
    instructions=system_prompt,
    model="gpt-6-luna"
)

print("\nBot:", response.output_text)