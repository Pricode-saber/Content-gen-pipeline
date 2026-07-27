<<<<<<< HEAD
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
=======
# ✨ Content Generation Pipeline

An AI-powered Content Generation Studio built with **Python**, **Streamlit**, **LangChain**, and **Google Gemini**. This application generates high-quality blogs, emails, reports, and social media content through a multi-stage AI pipeline with grammar enhancement, SEO optimization, quality evaluation, and export capabilities.

---

## 🚀 Features

- 🤖 Google Gemini AI integration
- 💬 ChatGPT-style conversational interface
- 📝 Generate multiple content types:
  - Blogs
  - Emails
  - Reports
  - Social Media Posts
- 🧠 Conversation memory & context awareness
- 📚 AI-generated outlines
- ✍️ Multi-stage content generation pipeline
- ✅ Grammar improvement
- 🔍 SEO optimization
- 📊 Quality evaluation & scoring
- 🔄 Automatic refinement loop
- 📈 Analytics Dashboard
- 💰 Token & Cost Tracking
- 📄 Export to:
  - PDF
  - DOCX
  - Markdown
- 🎨 Modern dark-themed Streamlit UI

---

# 🏗️ Pipeline Architecture

```
User Prompt
      │
      ▼
Outline Generation
      │
      ▼
Content Writing
      │
      ▼
Grammar Enhancement
      │
      ▼
SEO Optimization
      │
      ▼
Content Evaluation
      │
      ▼
Refinement Loop (if required)
      │
      ▼
Final Content
```

---

# 📂 Project Structure

```
Content-gen-pipeline/
│
├── app.py
├── config.py
├── requirements.txt
├── .env
│
├── assets/
│   └── styles.css
│
├── components/
│   └── sidebar.py
│
├── exports/
│   ├── pdf_export.py
│   ├── docx_export.py
│   └── markdown_export.py
│
├── pipeline/
│   ├── chain.py
│   ├── outline.py
│   ├── writer.py
│   ├── grammar.py
│   ├── seo.py
│   ├── evaluator.py
│   └── refiner.py
│
├── utils/
│   ├── context.py
│   └── token_counter.py
│
└── cost_tracker.py
```

---

# 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- Google Gemini API
- HTML/CSS
- Markdown
- python-docx
- ReportLab

---

# ⚙️ Installation

## Clone the repository

```bash
git clone https://github.com/yourusername/Content-gen-pipeline.git

cd Content-gen-pipeline
```

---

## Create a virtual environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configure API Key

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## Run the application

```bash
streamlit run app.py
```

---

# 📸 Screenshots

> Add screenshots of your application here.

Example:

- Home Page
- Content Generation
- Analytics Dashboard
- Export Options

---

# 📊 Example Workflow

```
User enters topic
        │
        ▼
Generate Outline
        │
        ▼
Write Content
        │
        ▼
Grammar Improvement
        │
        ▼
SEO Optimization
        │
        ▼
Evaluate Quality
        │
        ▼
Refine if Needed
        │
        ▼
Download PDF / DOCX / Markdown
```

---

# 🎯 Future Improvements

- Image generation support
- Multi-language content generation
- Citation & reference generation
- Team collaboration
- Cloud deployment
- Voice input
- RAG integration
- Multiple LLM provider support

---

# 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch

```bash
git checkout -b feature-name
```

3. Commit changes

```bash
git commit -m "Added new feature"
```

4. Push to GitHub

```bash
git push origin feature-name
```

5. Open a Pull Request

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Pritish Sabharwal**

B.Tech Information Technology

AI • Machine Learning • LLM Applications • Full Stack Development

GitHub: https://github.com/yourusername

---

⭐ If you found this project helpful, consider giving it a star!
>>>>>>> ae7cf71a200eabcfe64fe7b419e9418c50339124
#   C o n t e n t - g e n - p i p e l i n e  
 