import anthropic

# This creates the "connection" to the AI. It finds your key automatically.
client = anthropic.Anthropic()

# This sends one message and waits for the answer.
message = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=200,
    messages=[
        {"role": "user", "content": "Say hello and explain what an IT help desk does in one sentence."}
    ],
)

# The answer comes back in a list. We print the text part.
# Keep only the text blocks and skip any thinking blocks.
text = "".join(block.text for block in message.content if block.type == "text")
print(text)