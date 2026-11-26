# AI IT Ticket Triage Assistant

A Python project that uses an LLM API to categorise and prioritise
fictional IT help desk tickets, stores the results in a SQL database,
and analyses trends.

## What it does
1. Sends each ticket to an LLM and asks for a category, priority,
   short summary and suggested first troubleshooting step (JSON).
2. Validates the output and handles malformed or unexpected replies.
3. Stores results in SQLite and uses SQL (GROUP BY, WHERE) to analyse trends.
4. Compares two runs to test how consistent the AI's answers are.

## Tech
Python, Anthropic API, SQLite, SQL

## How to run
1. Install libraries: `pip install -r requirements.txt`
2. Set your API key as an environment variable `ANTHROPIC_API_KEY`
3. `python triage.py`, then `python database.py`, then `python queries.py`

## Findings
- Category counts: Hardware (4) and Account Access (4) were the most common, followed by Software (3), Network (3), Security (2), Email (2), and Storage (1).
- High priority: 5 of 19 tickets were rated high: two Security (suspicious email, possible malware), one office-wide Network outage, one customer portal error affecting members, and the payroll system outage. All hardware tickets were rated low.
- Consistency across two runs: 19/19 matched on both category and priority.
- Ambiguous tickets: some tickets could fit more than one category, e.g. the customer portal error (Account Access vs Software) and the missing shared drive files (labelled "Other" in one run, "Storage" in another).

## Limitations
- All tickets are fictional and the sample is small (20 tickets).

## What I learned
- LLM