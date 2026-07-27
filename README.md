<<<<<<< HEAD
# Content Generation Pipeline

An automated pipeline for generating high-quality content using AI (OpenAI API) with built-in quality evaluation, cost tracking, and structured output management.

## Features

- **Multiple Content Types**: Generate blogs, emails, social media posts, and reports
- **Quality Evaluation**: Automatic assessment of content quality across multiple metrics
- **Cost Tracking**: Monitor API usage and associated costs
- **Structured Outputs**: Organized file structure for generated content
- **Configurable**: Extensive configuration via environment variables and CLI arguments
- **Extensible**: Easy to add new content types and evaluation metrics

## Project Structure

```
Content-Generation-Pipeline/
├── app.py              # Main entry point (CLI)
├── config.py           # Configuration management
├── pipeline.py         # Core pipeline logic
├── evaluator.py        # Quality evaluation module
├── cost_tracker.py     # API cost tracking
├── requirements.txt    # Python dependencies
├── README.md           # This file
├── prompts/            # AI prompt templates
│   ├── blog.py
│   ├── email.py
│   ├── social.py
│   └── report.py
├── templates/          # Output formatting templates
│   ├── blog_template.txt
│   ├── email_template.txt
│   └── linkedin_template.txt
├── utils/              # Utility modules
│   ├── __init__.py
│   ├── logger.py       # Logging configuration
│   └── helper.py       # Helper functions
└── test/               # Test suite
    ├── __init__.py
    ├── test_pipeline.py
    └── test_quality.py
```

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd Content-Generation-Pipeline
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your OpenAI API key and other settings
   ```

## Usage

### Basic Usage

```bash
python app.py --topic "The Future of AI" --type blog
```

### Advanced Usage

```bash
python app.py \
    --topic "Q4 Marketing Strategy" \
    --type report \
    --language en \
    --output-dir ./my_reports \
    --no-quality-check \
    --no-cost-tracking
```

### Command-Line Arguments

| Argument | Description | Default |
|----------|-------------|---------|
| `--topic` | Topic for content generation | (required) |
| `--type` | Content type (blog, email, social, report) | blog |
| `--language` | Output language code | en |
| `--no-quality-check` | Skip quality evaluation | False |
| `--no-cost-tracking` | Skip cost tracking | False |
| `--output-dir` | Output directory | outputs |

## Configuration

Configuration is managed through environment variables (see `config.py`):

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | OpenAI API key | - |
| `OPENAI_MODEL` | Model to use | gpt-4 |
| `OPENAI_TEMPERATURE` | Generation temperature | 0.7 |
| `OPENAI_MAX_TOKENS` | Max tokens per request | 2048 |
| `MIN_QUALITY_SCORE` | Minimum quality threshold | 0.7 |
| `COST_PER_TOKEN` | Cost per token in USD | 0.00003 |

## Quality Metrics

The evaluator assesses content on five dimensions:

1. **Length** - Appropriateness for content type
2. **Readability** - Sentence structure and complexity
3. **Structure** - Paragraphs, headings, formatting
4. **Keyword Density** - Vocabulary diversity
5. **Originality** - Transition words, statistics, engaging elements

## Testing

Run the test suite:

```bash
python -m pytest test/ -v
```

## License

[MIT License](LICENSE)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

=======
# Content-gen-pipeline
>>>>>>> c51e9c5e2dde9eaff3a480b04675967d637c6d0e
