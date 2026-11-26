import json
import anthropic
from tickets import tickets   # loads the list from tickets.py

client = anthropic.Anthropic()

# These are the instructions we give the AI so it answers in a predictable format.
instructions = """You are an IT help desk triage assistant.
For the ticket you are given, reply with JSON only. No extra words.
Use exactly these fields:
{
  "category": one of "Account Access", "Network", "Hardware", "Software", "Email", "Security", "Other", "Storage",
  "priority": one of "low", "medium", "high",
  "summary": a short summary in under 15 words,
  "first_step": one suggested first troubleshooting step
}
Rate priority "high" only if many people are affected, money or members are impacted, or there is a security risk."""

results = []

for ticket in tickets:
    message = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=300,
        system=instructions,
        messages=[{"role": "user", "content": ticket["text"]}],
    )

    # The reply is a list of blocks. Keep only the blocks that contain text.
    reply = "".join(
        block.text for block in message.content if block.type == "text"
    ).strip()

    # Sometimes the AI wraps JSON in ```json ... ``` marks. This removes them.
    reply = reply.replace("```json", "").replace("```", "").strip()

    try:
        data = json.loads(reply)    # turns the text into a Python dictionary
        data["id"] = ticket["id"]
        data["text"] = ticket["text"]
        results.append(data)
        print(ticket["id"], "|", data["category"], "|", data["priority"], "|", data["summary"])
    except json.JSONDecodeError:
        print(ticket["id"], "| Could not read the AI's reply:", reply)

# Save everything to a file so we can use it in the next step.
with open("results.json", "w") as f:
    json.dump(results, f, indent=2)

print("Done. Saved", len(results), "results to results.json")