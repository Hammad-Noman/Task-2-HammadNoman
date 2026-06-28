# Automated Copywriting & Tone Transformer

A simple CLI tool that generates platform-tailored marketing copy using the OpenAI API (`gpt-4o-mini`).

---

## Setup

**1. Install dependencies**

```bash
pip install -r requirements.txt
```

**2. Create your `.env` file**

```bash
cp .env.example .env
```

Open `.env` and replace `sk-your-api-key-here` with your real [OpenAI API key](https://platform.openai.com/api-keys).

---

## Usage

```bash
python run.py --product_name "..." --description "..." [options]
```

### Arguments

| Argument | Required | Default | Description |
|---|---|---|---|
| `--product_name` | Yes | — | Name of the product |
| `--description` | Yes | — | Short product description |
| `--platform` | No | `linkedin` | `linkedin`, `instagram`, `twitter`, `email` |
| `--tone` | No | `professional` | `professional`, `witty`, `casual`, `persuasive` |
| `--temperature` | No | `0.7` | Creativity level (0–2) |
| `--top_p` | No | `0.9` | Nucleus sampling (0–1) |

---

## Examples

**LinkedIn post — professional tone**
```bash
python run.py \
  --product_name "AquaFlow Smart Bottle" \
  --description "A self-cleaning water bottle with hydration reminders" \
  --platform linkedin \
  --tone professional
```

**Tweet — witty tone**
```bash
python run.py \
  --product_name "AquaFlow Smart Bottle" \
  --description "A self-cleaning water bottle with hydration reminders" \
  --platform twitter \
  --tone witty
```

**Instagram caption — casual tone**
```bash
python run.py \
  --product_name "AquaFlow Smart Bottle" \
  --description "A self-cleaning water bottle with hydration reminders" \
  --platform instagram \
  --tone casual
```

**Marketing email — persuasive tone**
```bash
python run.py \
  --product_name "AquaFlow Smart Bottle" \
  --description "A self-cleaning water bottle with hydration reminders" \
  --platform email \
  --tone persuasive
```

**Boost creativity with higher temperature**
```bash
python run.py \
  --product_name "AquaFlow Smart Bottle" \
  --description "A self-cleaning water bottle with hydration reminders" \
  --platform instagram \
  --tone witty \
  --temperature 1.2 \
  --top_p 0.95
```

---

## Sample Output

```
Generating witty copy for twitter...

============================================================
Platform : Twitter
Tone     : Witty
Chars    : 241
============================================================
Your water bottle can't remind you to drink water. AquaFlow can — and it cleans itself too.
Imagine that. 💧 #StayHydrated #AquaFlow
============================================================
```
