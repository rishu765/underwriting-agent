import os
from dotenv import load_dotenv
from anthropic import Anthropic

# Load environment variables from .env into the program
load_dotenv()

# Create a client using your API key
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

# Send one message to Claude
response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=200,
    messages=[
        {"role": "user", "content": "Say hello and confirm you're working."}
    ]
)

# Print Claude's reply
print(response.content[0].text)