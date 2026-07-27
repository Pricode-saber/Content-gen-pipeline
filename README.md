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
