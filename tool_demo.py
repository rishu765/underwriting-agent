import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

tools = [
    {
        "name": "check_credit_score",
        "description": "Look up an applicant's credit score by their applicant ID.",
        "input_schema": {
            "type": "object",
            "properties": {
                "applicant_id": {"type": "string", "description": "The applicant's ID, e.g. 'APP001'"}
            },
            "required": ["applicant_id"]
        }
    }
]

def check_credit_score(applicant_id):
    return {"applicant_id": applicant_id, "credit_score": 720}

# Step 1: keep track of the full conversation so far
messages = [
    {"role": "user", "content": "What is the credit score for applicant APP001?"}
]

# Step 2: first call — Claude will likely respond with a tool_use request
response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=500,
    tools=tools,
    messages=messages
)

# Step 3: add Claude's response (the tool request) to the conversation history
messages.append({"role": "assistant", "content": response.content})

# Step 4: find the tool_use block and actually run the function
for block in response.content:
    if block.type == "tool_use":
        result = check_credit_score(**block.input)   # actually call your real function

        # Step 5: send the result back to Claude, linked to the tool_use id
        messages.append({
            "role": "user",
            "content": [
                {
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": str(result)
                }
            ]
        })

# Step 6: call Claude again — now it has the info it asked for
final_response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=500,
    tools=tools,
    messages=messages
)

print(final_response.content[0].text)