import json

with open("results_run1.json") as f:
    run1 = {r["id"]: r for r in json.load(f)}
with open("results_run2.json") as f:
    run2 = {r["id"]: r for r in json.load(f)}

same_category = 0
same_priority = 0
total = 0

for ticket_id in run1:
    if ticket_id not in run2:
        continue
    total += 1
    a, b = run1[ticket_id], run2[ticket_id]

    if a["category"] == b["category"]:
        same_category += 1
    else:
        print(f"Ticket {ticket_id}: category changed, {a['category']} -> {b['category']}")

    if a["priority"] == b["priority"]:
        same_priority += 1
    else:
        print(f"Ticket {ticket_id}: priority changed, {a['priority']} -> {b['priority']}")

print(f"\nSame category: {same_category}/{total}")
print(f"Same priority: {same_priority}/{total}")