
from openai import OpenAI

client = OpenAI()

print("Calling OpenAI…")
resp = client.responses.create(
    model="gpt-5",
    input="Say hello in one word."
)
print("Response:", resp.output_text)