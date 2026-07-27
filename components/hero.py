import streamlit as st


def hero():
    st.markdown(
        """
<div class="main-content">

    <section class="hero">

        <div class="hero-left">

            <div class="hero-badge">
                <span class="hero-badge-dot"></span>
                Powered by Gemini 2.5 Flash
            </div>

            <h1 class="hero-title">
                Create <span>Better Content</span><br>
                with AI
            </h1>

            <p class="hero-description">
                Generate high-quality blogs, articles, emails, social posts and
                marketing content in seconds with an elegant AI workflow.
            </p>

            <div class="hero-features">

                <div class="feature-pill">
                    <div class="feature-icon">⚡</div>
                    Fast Generation
                </div>

                <div class="feature-pill">
                    <div class="feature-icon">🔍</div>
                    SEO Optimized
                </div>

                <div class="feature-pill">
                    <div class="feature-icon">🌍</div>
                    Multi-language
                </div>

                <div class="feature-pill">
                    <div class="feature-icon">🧠</div>
                    Human-like Writing
                </div>

            </div>

        </div>

        <div class="hero-right">

            <div class="hero-circle"></div>

            <div class="hero-card">

                <div class="hero-ai">🤖</div>

                <h3>AI Content Studio</h3>

                <p>
                    Smart generation powered by Gemini with SEO,
                    grammar and refinement built in.
                </p>

            </div>

            <div class="floating-tag tag-one">
                ✨ AI Powered
            </div>

            <div class="floating-tag tag-two">
                🚀 Premium UI
            </div>

        </div>

    </section>

</div>
        """,
        unsafe_allow_html=True,
    )
