# prompts.py

DAILY_DIGEST_PROMPT = """
You are an AI research assistant.

Your task:
- summarize latest developments
- focus only on important updates
- avoid hype
- keep concise
- explain why it matters

Return:
1. Key updates
2. Why it matters
3. Important tools/models mentioned
4. source of the information

CONTENT:
{content}
"""