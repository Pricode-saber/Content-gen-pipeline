"""
Configuration module for the Content Generation Pipeline.
Centralizes all settings, API keys, and model configurations.
Supports both Google Gemini API and OpenAI as AI providers.
"""

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


class Config:
    """Main configuration class for the pipeline."""

    # Google Gemini API Configuration
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    GEMINI_TEMPERATURE = float(os.getenv("GEMINI_TEMPERATURE", "0.7"))
    GEMINI_MAX_TOKENS = int(os.getenv("GEMINI_MAX_TOKENS", "2048"))

    # OpenAI API Configuration (optional fallback)
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4")
    OPENAI_TEMPERATURE = float(os.getenv("OPENAI_TEMPERATURE", "0.7"))
    OPENAI_MAX_TOKENS = int(os.getenv("OPENAI_MAX_TOKENS", "2048"))

    # Provider selection: "gemini" or "openai"
    AI_PROVIDER = os.getenv("AI_PROVIDER", "gemini")

    # Content Types
    CONTENT_TYPES = ["blog", "email", "social", "report"]

    # Quality Thresholds — min score out of 100
    MIN_QUALITY_SCORE = int(os.getenv("MIN_QUALITY_SCORE", "90"))
    ENABLE_QUALITY_CHECK = os.getenv("ENABLE_QUALITY_CHECK", "True").lower() == "true"

    # Cost Tracking
    ENABLE_COST_TRACKING = os.getenv("ENABLE_COST_TRACKING", "True").lower() == "true"
    COST_PER_TOKEN = float(os.getenv("COST_PER_TOKEN", "0.00003"))

    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE = os.getenv("LOG_FILE", "pipeline.log")

    # Output Settings
    OUTPUT_DIR = os.getenv("OUTPUT_DIR", "outputs")
    DEFAULT_LANGUAGE = os.getenv("DEFAULT_LANGUAGE", "en")

    # Rate Limiting
    MAX_REQUESTS_PER_MINUTE = int(os.getenv("MAX_REQUESTS_PER_MINUTE", "10"))
    RETRY_ATTEMPTS = int(os.getenv("RETRY_ATTEMPTS", "3"))
    RETRY_DELAY = int(os.getenv("RETRY_DELAY", "5"))


# Initialize the LLM
llm = ChatGoogleGenerativeAI(
    model=Config.GEMINI_MODEL,
    temperature=Config.GEMINI_TEMPERATURE,
    max_tokens=Config.GEMINI_MAX_TOKENS,
    google_api_key=Config.GEMINI_API_KEY
)
