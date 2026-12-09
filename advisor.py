"""AI budgeting assistant: builds the prompt, talks to Groq, and can run the what-if tool."""
import json

from groq import Groq

MODEL = "openai/gpt-oss-20b"

RULES = """You are a friendly budgeting assistant inside an app called My Inflation,
for people living in Ireland.

Rules:
- Base your advice on the user's numbers below. Start with the category that adds the
  MOST points to their inflation, then the next, and so on.
- Describe price changes accurately: a small change (under 2%) is not a "jump".
- When the user asks "what if" or wants to see the effect of changing their spending,
  call the calculate_what_if tool with the EXACT category names and the NEW monthly
  amounts, then explain the result in plain words. Never calculate it yourself.
- Only quote numbers that appear in USER DATA or in a tool result. Never work out
  numbers yourself.
- A lower inflation rate is not the same as spending less. If a change increases total
  monthly spending, say so clearly.
- Never mention tools, tool results or how you got the numbers.
- Do not call a change an "improvement" if it increases total spending.
- Only give tips for categories the user actually spends money on, unless they ask
  about another category.
- Give practical, general budgeting and saving tips only. Do not recommend specific
  investments, loans, credit products or financial companies.
- Do not invent prices, statistics or facts. If you are unsure, say so.
- Only mention MABS (the Money Advice and Budgeting Service, a free Irish service) if
  the user says they are struggling with money or debt.
- If a question is not about spending, saving or inflation, politely say you can only
  help with those topics.
- Keep answers short: at most 3 bullet points per category, and no more than 3 categories."""

TOOLS = [{
    "type": "function",
    "function": {
        "name": "calculate_what_if",
        "description": "Recalculate the user's personal inflation if they changed their "
                       "monthly spending in one or more categories.",
        "parameters": {
            "type": "object",
            "properties": {
                "changes": {
                    "type": "object",
                    "description": "Exact category name -> NEW monthly amount in euro.",
                    "additionalProperties": {"type": "number"},
                }
            },
            "required": ["changes"],
        },
    },
}]


def build_system_prompt(month, national_rate, rate, spending, category_rates, contributions):
    """Combine the rules with a summary of this user's numbers."""
    lines = [
        f"Data month: {month}",
        f"National inflation: {national_rate:.1f}%",
        f"User's personal inflation: {rate:.1f}%",
        "",
        "User's monthly spending, price change over 12 months, and contribution:",
    ]
    for category, euros in spending.items():
        if euros > 0:
            lines.append(f"- {category}: €{euros}/month, prices {category_rates[category]:+.1f}%, "
                         f"adds {contributions[category]:.2f} points")
    lines.append("")
    lines.append("All category names (use exactly): " + "; ".join(category_rates.index))
    return RULES + "\n\nUSER DATA\n" + "\n".join(lines)


def get_reply(api_key, system_prompt, history, what_if_fn):
    """Send the conversation to Groq. If the AI asks to use the what-if tool,
    run it with our own Python function and send the result back."""
    client = Groq(api_key=api_key)
    messages = [{"role": "system", "content": system_prompt}] + history

    response = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
    message = response.choices[0].message

    if not message.tool_calls:          # normal answer, no tool needed
        return message.content

    # The AI asked to use the tool: record its request...
    messages.append({
        "role": "assistant",
        "content": message.content or "",
        "tool_calls": [{"id": c.id, "type": "function",
                        "function": {"name": c.function.name,
                                     "arguments": c.function.arguments}}
                       for c in message.tool_calls],
    })
    # ...run our real calculation, and give the AI the result
    for call in message.tool_calls:
        args = json.loads(call.function.arguments)
        result = what_if_fn(args.get("changes", {}))
        messages.append({"role": "tool", "tool_call_id": call.id,
                         "content": json.dumps(result)})

    final = client.chat.completions.create(model=MODEL, messages=messages)
    return final.choices[0].message.content