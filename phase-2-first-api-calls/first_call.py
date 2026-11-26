"""
Lesson 3: your first API call to Claude.

Run from the ai-enginnering folder (so load_dotenv() finds the .env file):
    python phase-2-first-api-calls/first_call.py
"""
from dotenv import load_dotenv
import anthropic

# 1. Load the secret key from the .env file into the environment
load_dotenv()

# 2. Create the client: the "waiter". It finds ANTHROPIC_API_KEY automatically
client = anthropic.Anthropic()

# 3. Send the request: the "order"
response = client.messages.create(
    model="claude-opus-5-5",  # practising on a budget? try "claude-haiku-5-5"
    max_tokens=16000,         # a ceiling, not a price: you pay only for tokens used
    messages=[
        {"role": "user", "content": "What is the capital of France? Answer in one sentence."}
    ],
)

# 4. Read the answer: content is a LIST of blocks (thinking, text, ...),
#    so print only the text blocks
for block in response.content:
    if block.type == "text":
        print(block.text)

# 5. Look at the extra info
print("stop_reason:", response.stop_reason)
print("input tokens:", response.usage.input_tokens)
print("output tokens:", response.usage.output_tokens)
