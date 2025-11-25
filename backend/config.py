import os
from dotenv import load_dotenv

load_dotenv()

# Models for Red Team analysis (OpenRouter IDs)
RED_TEAM_MODELS = [
    "anthropic/claude-3.5-sonnet",
    "openai/gpt-4o-2024-08-06",
    "google/gemini-pro-1.5",
    "meta-llama/llama-3.1-405b-instruct",
]

# Model for synthesis/judgment
CHAIRMAN_MODEL = "anthropic/claude-3.5-sonnet"

# Default techniques (if user doesn't select)
DEFAULT_TECHNIQUES = [
    "load_bearing_assumptions",
    "pre_mortem",
    "steelman_opposition",
    "second_order_effects",
    "the_real_problem",
]

# Technique-to-model assignment strategy
# Options: "round_robin", "random", "capability_matched"
ASSIGNMENT_STRATEGY = "round_robin"

# API Keys
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
