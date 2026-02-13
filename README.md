# crypto-whale-tracker

Crypto whale tracker — analyze large on-chain transactions and get AI-powered market interpretation

## Setup
```bash
cp .env.example .env  # add ANTHROPIC_API_KEY
pip install -r requirements.txt
uvicorn src.api:app --reload
```
