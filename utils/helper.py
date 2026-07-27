"""
Helper utility functions for the Content Generation Pipeline.
Provides common utilities used across modules.
"""

import os
import re
import json
import time
import hashlib
from functools import wraps
from datetime import datetime
from typing import Dict, Any, Callable, Optional

from config import Config
from utils.logger import setup_logger

logger = setup_logger(__name__)


def load_prompt_template(content_type: str) -> str:
    """
    Load the system prompt template for a given content type.

    Args:
        content_type: Type of content (blog, email, social, report)

    Returns:
        System prompt string for the content type
    """
    prompt_map = {
        "blog": "prompts.blog.BLOG_SYSTEM_PROMPT",
        "email": "prompts.email.EMAIL_SYSTEM_PROMPT",
        "social": "prompts.social.SOCIAL_SYSTEM_PROMPT",
        "report": "prompts.report.REPORT_SYSTEM_PROMPT"
    }

    module_path = prompt_map.get(content_type)
    if not module_path:
        logger.warning(f"No prompt template found for '{content_type}', using default")
        return "You are a helpful content writer. Generate high-quality content."

    try:
        # Dynamic import to match the module structure
        module_name, var_name = module_path.rsplit(".", 1)
        module = __import__(module_name, fromlist=[var_name])
        return getattr(module, var_name)
    except (ImportError, AttributeError) as e:
        logger.error(f"Failed to load prompt for '{content_type}': {e}")
        return "You are a helpful content writer. Generate high-quality content."


def save_content(
    content: str,
    content_type: str,
    topic: str,
    output_dir: str = Config.OUTPUT_DIR,
    metadata: Optional[Dict[str, Any]] = None
) -> str:
    """
    Save generated content to a file with metadata.

    Args:
        content: The generated content text
        content_type: Type of content
        topic: The topic of the content
        output_dir: Directory to save the content
        metadata: Optional metadata to save alongside content

    Returns:
        Path to the saved content file
    """
    # Sanitize topic for filename
    safe_topic = re.sub(r'[^\w\s-]', '', topic).strip().lower()
    safe_topic = re.sub(r'[-\s]+', '_', safe_topic)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{content_type}_{safe_topic}_{timestamp}"

    # Create content type subdirectory
    type_dir = os.path.join(output_dir, content_type)
    os.makedirs(type_dir, exist_ok=True)

    # Save content
    content_path = os.path.join(type_dir, f"{filename}.txt")
    with open(content_path, "w", encoding="utf-8") as f:
        f.write(content)
    logger.info(f"Content saved to {content_path}")

    # Save metadata if provided
    if metadata:
        metadata_path = os.path.join(type_dir, f"{filename}_metadata.json")
        with open(metadata_path, "w", encoding="utf-8") as f:
            json.dump(metadata, f, indent=2)
        logger.debug(f"Metadata saved to {metadata_path}")

    return content_path


def retry_on_failure(
    max_attempts: int = 3,
    delay: int = 5,
    backoff_factor: float = 2.0
) -> Callable:
    """
    Decorator for retrying functions on failure with exponential backoff.

    Args:
        max_attempts: Maximum number of retry attempts
        delay: Initial delay between retries in seconds
        backoff_factor: Factor to increase delay each attempt

    Returns:
        Decorated function with retry logic
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            current_delay = delay

            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    if attempt < max_attempts:
                        logger.warning(
                            f"Attempt {attempt}/{max_attempts} failed: {e}. "
                            f"Retrying in {current_delay}s..."
                        )
                        time.sleep(current_delay)
                        current_delay *= backoff_factor
                    else:
                        logger.error(
                            f"All {max_attempts} attempts failed. "
                            f"Last error: {e}"
                        )
                        raise last_exception
            return None
        return wrapper
    return decorator


def generate_content_hash(content: str) -> str:
    """
    Generate a hash for content to track duplicates.

    Args:
        content: Content string to hash

    Returns:
        SHA-256 hash of the content
    """
    return hashlib.sha256(content.encode()).hexdigest()


def truncate_text(text: str, max_length: int = 100) -> str:
    """
    Truncate text to a specified length with ellipsis.

    Args:
        text: Text to truncate
        max_length: Maximum length before truncation

    Returns:
        Truncated text string
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


def format_timestamp(timestamp: Optional[str] = None) -> str:
    """
    Format a timestamp for display.

    Args:
        timestamp: ISO format timestamp string (uses current time if None)

    Returns:
        Formatted timestamp string
    """
    if timestamp:
        dt = datetime.fromisoformat(timestamp)
    else:
        dt = datetime.now()
    return dt.strftime("%B %d, %Y at %I:%M %p")

