"""
Automated Copywriting & Tone Transformer
Generates tailored marketing copy using the OpenAI API.
"""

import argparse
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, field_validator

# Load API key from .env file
load_dotenv()


# ---------------------------------------------------------------------------
# Pydantic model — validates the generated copy before we print it
# ---------------------------------------------------------------------------

class GeneratedCopy(BaseModel):
    platform: str
    tone: str
    copy_text: str
    character_count: int

    @field_validator("character_count")
    @classmethod
    def count_must_be_positive(cls, v: int) -> int:
        if v <= 0:
            raise ValueError("character_count must be greater than 0")
        return v


# ---------------------------------------------------------------------------
# Prompt builder — injects platform-specific constraints
# ---------------------------------------------------------------------------

def build_prompt(product_name: str, description: str, platform: str, tone: str) -> str:
    """Return a prompt that tells the model exactly what to write."""

    # Platform-specific instructions
    platform_rules = {
        "linkedin": (
            "Write a professional LinkedIn post. "
            "Keep it under 3,000 characters. "
            "Use short paragraphs and end with a thought-provoking question or call to action."
        ),
        "instagram": (
            "Write an Instagram caption. "
            "Keep it under 2,200 characters. "
            "Include 5–10 relevant hashtags and at least 2 emojis to boost engagement."
        ),
        "twitter": (
            "Write a tweet. "
            "It MUST be under 280 characters (including spaces). "
            "Be punchy, concise, and end with a hook or question."
        ),
        "email": (
            "Write a marketing email. "
            "Include a compelling Subject Line on the first line (format: 'Subject: ...'), "
            "a short personalized opening, the core value proposition, "
            "and a clear Call-To-Action (CTA) at the end."
        ),
    }

    rules = platform_rules[platform]

    prompt = f"""You are an expert marketing copywriter.

Product name: {product_name}
Product description: {description}
Tone: {tone}
Platform: {platform}

Platform instructions:
{rules}

Write copy that perfectly matches the requested tone and platform constraints.
Return only the final copy — no explanations, no labels, no extra commentary.
"""
    return prompt


# ---------------------------------------------------------------------------
# API call
# ---------------------------------------------------------------------------

def generate_copy(
    product_name: str,
    description: str,
    platform: str,
    tone: str,
    temperature: float,
    top_p: float,
) -> GeneratedCopy:
    """Call the OpenAI API and return a validated GeneratedCopy object."""

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Error: OPENAI_API_KEY is not set. Add it to your .env file.")
        sys.exit(1)

    client = OpenAI(api_key=api_key)
    prompt = build_prompt(product_name, description, platform, tone)

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            top_p=top_p,
        )
    except Exception as e:
        print(f"Error calling OpenAI API: {e}")
        sys.exit(1)

    copy_text = response.choices[0].message.content.strip()

    # Validate with Pydantic before returning
    result = GeneratedCopy(
        platform=platform,
        tone=tone,
        copy_text=copy_text,
        character_count=len(copy_text),
    )
    return result


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate marketing copy tailored to a platform and tone."
    )

    parser.add_argument(
        "--product_name",
        required=True,
        help="Name of the product or service (e.g. 'AquaFlow Water Bottle')",
    )
    parser.add_argument(
        "--description",
        required=True,
        help="Short description of the product (e.g. 'A self-cleaning smart bottle')",
    )
    parser.add_argument(
        "--platform",
        choices=["linkedin", "instagram", "twitter", "email"],
        default="linkedin",
        help="Target platform (default: linkedin)",
    )
    parser.add_argument(
        "--tone",
        choices=["professional", "witty", "casual", "persuasive"],
        default="professional",
        help="Writing tone (default: professional)",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.7,
        help="Sampling temperature 0–2, higher = more creative (default: 0.7)",
    )
    parser.add_argument(
        "--top_p",
        type=float,
        default=0.9,
        help="Nucleus sampling probability 0–1 (default: 0.9)",
    )

    return parser.parse_args()


def main() -> None:
    args = parse_args()

    print(f"\nGenerating {args.tone} copy for {args.platform}...\n")

    result = generate_copy(
        product_name=args.product_name,
        description=args.description,
        platform=args.platform,
        tone=args.tone,
        temperature=args.temperature,
        top_p=args.top_p,
    )

    # Pretty-print the validated result
    print("=" * 60)
    print(f"Platform : {result.platform.capitalize()}")
    print(f"Tone     : {result.tone.capitalize()}")
    print(f"Chars    : {result.character_count}")
    print("=" * 60)
    print(result.copy_text)
    print("=" * 60)


if __name__ == "__main__":
    main()
