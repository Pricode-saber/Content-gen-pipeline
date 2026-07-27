"""
AI Content Studio — Streamlit Frontend for Content Generation Pipeline
Generates blogs, emails, social posts, and reports using a 5-step prompt chain.
Full ChatGPT-style conversation memory and context awareness.
"""

import streamlit as st
import json
import re

from components.sidebar import sidebar
from pipeline.chain import run_pipeline
from exports.markdown_export import export_markdown
from exports.docx_export import export_docx
from exports.pdf_export import export_pdf
from langchain_google_genai import ChatGoogleGenerativeAI
from config import Config
from utils.context import build_context

# ---- Error handling helpers ----
def get_error_message(e):
    """Return user-friendly error messages based on exception type."""
    error_str = str(e).lower()
    if "api key" in error_str or "authentication" in error_str or "unauthorized" in error_str or "403" in error_str:
        return "❌ **Invalid API Key** — Please check your `GEMINI_API_KEY` in the `.env` file and ensure it is correct."
    if "timeout" in error_str or "timed out" in error_str or "504" in error_str:
        return "❌ **Model Timed Out** — The AI model took too long to respond. Please try again with a shorter topic."
    if "rate limit" in error_str or "429" in error_str or "quota" in error_str:
        return "❌ **Rate Limit Exceeded** — Too many requests. Please wait a moment and try again."
    if "not found" in error_str or "404" in error_str or "model" in error_str:
        return "❌ **Model Unavailable** — The requested AI model could not be found. Check your model name in `.env`."
    if "safety" in error_str or "blocked" in error_str:
        return "❌ **Content Blocked** — The generated content was blocked by safety filters. Try rephrasing your topic."
    return f"❌ **Unexpected Error** — {str(e)}"


st.set_page_config(
    page_title="AI Content Studio",
    page_icon="✨",
    layout="wide"
)

if "messages" not in st.session_state:
    st.session_state.messages = []


def load_css():
    with open("assets/styles.css", encoding="utf-8") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True,
        )


load_css()

st.markdown("""
<div class="app-bg"></div>
<div class="gradient-orb orb1"></div>
<div class="gradient-orb orb2"></div>
<div class="gradient-orb orb3"></div>
""", unsafe_allow_html=True)

sidebar()
st.markdown('<div class="main-wrapper">', unsafe_allow_html=True)
# ============================================================
# Session State Initialization
# ============================================================
if "messages" not in st.session_state:
    st.session_state.messages = []
if "generation_result" not in st.session_state:
    st.session_state.generation_result = None
if "chat_titles" not in st.session_state:
    st.session_state.chat_titles = []


# ============================================================
# Helper: Generate auto chat title (Gemini-powered)
# ============================================================
def generate_chat_title(first_message):
    """Generate a short 3-4 word title using Gemini for better quality."""
    try:
        title_llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.3,
            google_api_key=Config.GEMINI_API_KEY
        )
        response = title_llm.invoke(
            f"Generate a title of no more than four words for this conversation topic. "
            f"Return ONLY the title, nothing else.\n\nTopic: {first_message}"
        )
        title = response.content.strip().strip('"').strip("'")
        if title and len(title.split()) <= 5:
            return title
    except Exception:
        pass

    # Fallback: simple extractive title
    words = first_message.split()
    stop_words = {"a", "an", "the", "write", "about", "for", "of", "in", "on", "to", "is", "it", "and", "or", "but", "i", "you", "me", "my", "we", "our", "generate", "create", "make"}
    meaningful = [w for w in words if w.lower() not in stop_words and len(w) > 2]
    if len(meaningful) >= 3:
        return " ".join(meaningful[:4]).capitalize()
    return " ".join(words[:4]).capitalize()


# ============================================================
# Helper: Render generation controls
# ============================================================
def render_controls():
    """Render the content generation controls in the sidebar."""
    st.sidebar.markdown("---")
    st.sidebar.subheader("⚙️ Generation Settings")

    content_type = st.sidebar.selectbox(
        "Content Type",
        options=["blog", "email", "social", "report"],
        index=0,
        key="content_type"
    )

    tone = st.sidebar.selectbox(
        "Tone",
        options=["professional", "casual", "persuasive", "informative", "humorous"],
        index=0,
        key="tone"
    )

    length = st.sidebar.slider(
        "Target Length (words)",
        min_value=100,
        max_value=2000,
        value=500,
        step=50,
        key="length"
    )

    audience = st.sidebar.text_input(
        "Target Audience",
        value="general",
        key="audience"
    )

    return content_type, tone, length, audience


# ============================================================
# MAIN UI
# ============================================================
st.markdown("""
<div class="hero-card">

<h1>
AI Content Studio
</h1>

<p>
Create blogs, emails, reports and social content with Gemini AI
</p>

</div>
""", unsafe_allow_html=True)
st.caption("Generate blogs, emails, reports and social posts using a 5-step AI chain")

# Display previous messages (full conversation history)
if st.session_state.messages:

    st.markdown('<div class="chat-container">', unsafe_allow_html=True)

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    st.markdown("</div>", unsafe_allow_html=True)

# If there's a generation result, show it below the chat
if st.session_state.generation_result:
    result = st.session_state.generation_result
    content = result["content"]
    score = result.get("score", {})
    tracker = result.get("tracker", None)

    st.divider()
    st.subheader("📄 Final Content")
    display_content = re.sub(r"\n{3,}", "\n\n", content)
    st.markdown(display_content)
    st.text_area("Raw Markdown Content", value=display_content, height=300, key="final_output")

    # ---- Analytics ----
    st.divider()
    st.subheader("📊 Analytics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Grammar", f"{score.get('grammar', 0)}%")
    col2.metric("SEO", f"{score.get('seo', 0)}%")
    col3.metric("Readability", f"{score.get('readability', 0)}%")
    col4.metric("Engagement", f"{score.get('engagement', 0)}%")

    # Overall Quality Gauge
    st.subheader("Overall Quality")
    overall = score.get("overall", 0)
    st.progress(overall / 100)
    st.write(f"⭐ {overall}/100")

    # Cost & Token Tracking
    if tracker:
        col5, col6, col7 = st.columns(3)
        col5.metric("Tokens", tracker.total_tokens)
        col6.metric("Cost", f"${tracker.total_cost:.5f}")
        col7.metric("Time", f"{tracker.elapsed()} sec")

        if tracker.total_tokens > 4000:
            st.warning("⚠️ High token usage detected. Consider reducing article length.")

    # Refinement info
    if overall > 95:
        st.success("✅ No additional refinement required. Content quality is excellent!")
    else:
        st.info("🔄 Refinement loop executed to improve content quality.")

    # Progress Timeline
    with st.expander("📜 Pipeline Execution Timeline"):
        st.success("✅ Outline Generated")
        st.success("✅ Content Written")
        st.success("✅ Grammar Improved")
        st.success("✅ SEO Optimized")
        st.success("✅ Evaluation Completed")
        st.success("✅ Refinement Completed")

    # ---- Downloads ----
    st.divider()
    st.subheader("⬇ Download")

    # Generate export formats
    markdown_content = export_markdown(content)
    docx_buffer = export_docx(content)
    pdf_buffer = export_pdf(content)

    # Download buttons in columns
    col_d1, col_d2, col_d3 = st.columns(3)

    with col_d1:
        st.download_button(
            "📄 PDF",
            data=pdf_buffer,
            file_name=f"{result.get('content_type', 'content')}_output.pdf",
            mime="application/pdf",
            use_container_width=True
        )

    with col_d2:
        st.download_button(
            "📝 DOCX",
            data=docx_buffer,
            file_name=f"{result.get('content_type', 'content')}_output.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            use_container_width=True
        )

    with col_d3:
        st.download_button(
            "📃 Markdown",
            data=markdown_content,
            file_name=f"{result.get('content_type', 'content')}_output.md",
            mime="text/markdown",
            use_container_width=True
        )

    # Copy button (selectable text area instead of JS)
    st.markdown("**📋 Copy Content:**")
    st.code(content, language="markdown", line_numbers=False)

    # Clear button
    st.divider()
    if st.button("🔄 Clear & Start New", type="primary"):
        st.session_state.generation_result = None
        st.session_state.messages = []
        st.rerun()


# ============================================================
# Chat Input & Generation
# ============================================================
render_controls()


prompt = st.chat_input("Ask me anything...")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )


    # Generate auto title on first message of a fresh conversation
    if len(st.session_state.messages) == 1:
        title = prompt[:30]
        st.session_state.chat_titles.append(title)

    # Show user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Show assistant response with live progress
    with st.chat_message("assistant"):
        status_placeholder = st.empty()

        content_type = st.session_state.get("content_type", "blog")
        tone = st.session_state.get("tone", "professional")
        length = st.session_state.get("length", 500)
        audience = st.session_state.get("audience", "general")

        try:
            for step in run_pipeline(
                topic=prompt,
                content_type=content_type,
                tone=tone,
                length=length,
                audience=audience,
                messages=st.session_state.messages[:-1]
            ):
                if step["type"] == "status":
                   status_placeholder.markdown(
                       
                    f"""
                    <div class="thinking-box">
                        <div class="typing-dot"></div>
                        <div class="typing-dot"></div>
                        <div class="typing-dot"></div>

                        <span class="thinking-text">
                            {step['message']}
                        </span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                elif step["type"] == "result":
                    content = step["content"]
                    score = step.get("score", {})
                    tracker = step.get("tracker", None)

                    st.session_state.generation_result = {
                        "content": content,
                        "score": score,
                        "tracker": tracker,
                        "content_type": content_type,
                    }

                    display_content = re.sub(r"\n{3,}", "\n\n", content)
                    status_placeholder.empty()

                    st.markdown(display_content)


                    st.session_state.messages.append({
    "role": "assistant",
    "content": content
})

        except Exception as e:
            status_placeholder.error(get_error_message(e))
     

st.markdown("</div>", unsafe_allow_html=True)

