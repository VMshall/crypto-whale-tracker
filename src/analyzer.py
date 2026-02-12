import os
import re
import json
import anthropic

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))


def analyze_whale_activity(transactions: list, token_context: str = "") -> dict:
    tx_summary = json.dumps(transactions[:20], indent=2)

    prompt = f"""You are a crypto on-chain analyst interpreting large wallet transactions.

Token/context: {token_context or 'Not specified'}

Transactions:
{tx_summary}

Respond ONLY with valid JSON:
{{
  "pattern": "string — pattern name (e.g. accumulation, distribution, exchange inflow, wash trading)",
  "market_interpretation": "string — 3-4 sentences: what this activity likely means for price action",
  "signal": "bullish|bearish|neutral",
  "confidence": "high|medium|low",
  "key_observations": [
    {{"observation": "string", "significance": "string"}}
  ],
  "risk_factors": ["string — alternative explanations or risks to this thesis"],
  "time_horizon": "string — when this signal is likely to materialize"
}}

Consider: exchange inflow/outflow patterns, wallet clustering, accumulation zones, distribution signs, and smart money vs retail flow."""

    response = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=1500,
        messages=[{"role": "user", "content": prompt}],
    )
    raw = response.content[0].text.strip()
    raw = re.sub(r"^```[a-z]*\n?", "", raw)
    raw = re.sub(r"\n?```$", "", raw)
    return json.loads(raw)
