import streamlit as st


# ==========================================================
# SESSION STATE
# ==========================================================

def init_sidebar_state():
    defaults = {
        "content_type": "blog",
        "messages": [],
        "generation_result": None,
        "chat_history": [],
        "current_chat": None,
        "tone": "professional",
        "audience": "general",
        "length": 500,
        "temperature": 0.7,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


# ==========================================================
# CHAT HELPERS
# ==========================================================

def save_current_chat():

    if not st.session_state.messages:
        return

    title = (
        st.session_state.messages[0]["content"][:35]
        if st.session_state.messages
        else "Untitled Chat"
    )

    chat = {
        "title": title,
        "messages": st.session_state.messages.copy(),
        "result": st.session_state.generation_result,
        "content_type": st.session_state.content_type,
        "tone": st.session_state.tone,
        "audience": st.session_state.audience,
        "length": st.session_state.length,
        "temperature": st.session_state.temperature,
    }

    history = st.session_state.chat_history

    history[:] = [
        c for c in history
        if c["title"] != title
    ]

    history.insert(0, chat)


def start_new_chat():

    save_current_chat()

    st.session_state.messages = []
    st.session_state.generation_result = None
    st.session_state.current_chat = None

    st.session_state.pop("final_output", None)

    st.rerun()


# ==========================================================
# SIDEBAR
# ==========================================================

def sidebar():

    init_sidebar_state()

    with st.sidebar:

        # --------------------------------------------------
        # BRANDING
        # --------------------------------------------------

        st.title("✨ AI Studio")

        st.caption("Powered by Gemini 2.5")

        st.caption("👨‍💻 Created by Pritish Sabharwal")

        st.divider()

        # --------------------------------------------------
        # NEW CHAT
        # --------------------------------------------------

        if st.button(
            "➕  New Chat",
            use_container_width=True,
            type="primary",
        ):
            start_new_chat()

        st.divider()

        # --------------------------------------------------
        # TEMPLATES
        # --------------------------------------------------

        st.subheader("📂 Templates")

        templates = {
            "blog": "📝 Blog",
            "email": "📧 Email",
            "social": "📱 Social Post",
            "report": "📄 Report",
        }

        for key, label in templates.items():

            selected = (
                key == st.session_state.content_type
            )

            if st.button(
                ("✅ " if selected else "") + label,
                key=f"template_{key}",
                use_container_width=True,
            ):

                st.session_state.content_type = key

                st.rerun()

        st.divider()

        # --------------------------------------------------
        # RECENT CHATS
        # --------------------------------------------------

        st.subheader("💬 Recent Chats")

        if len(st.session_state.chat_history) == 0:

            st.caption("No previous chats.")

        else:

            for idx, chat in enumerate(st.session_state.chat_history):

                col1, col2 = st.columns([5, 1])

                with col1:

                    if st.button(
                        f"🗨️ {chat['title']}",
                        key=f"chat_{idx}",
                        use_container_width=True,
                    ):

                        st.session_state.messages = chat["messages"]

                        st.session_state.generation_result = chat["result"]

                        st.session_state.content_type = chat["content_type"]

                        st.session_state.tone = chat["tone"]

                        st.session_state.audience = chat["audience"]

                        st.session_state.length = chat["length"]

                        st.session_state.temperature = chat["temperature"]

                        st.session_state.current_chat = idx

                        st.rerun()

                with col2:

                    if st.button(
                        "🗑️",
                        key=f"delete_chat_{idx}",
                    ):

                        st.session_state.chat_history.pop(idx)

                        st.rerun()

        st.divider()

        # --------------------------------------------------
        # GENERATION SETTINGS
        # --------------------------------------------------

        st.subheader("⚙️ Generation Settings")

        st.session_state.tone = st.selectbox(
            "Tone",
            [
                "professional",
                "friendly",
                "formal",
                "casual",
                "persuasive",
                "creative",
            ],
            index=[
                "professional",
                "friendly",
                "formal",
                "casual",
                "persuasive",
                "creative",
            ].index(st.session_state.tone),
        )

        st.session_state.audience = st.selectbox(
            "Audience",
            [
                "general",
                "students",
                "developers",
                "business",
                "customers",
            ],
            index=[
                "general",
                "students",
                "developers",
                "business",
                "customers",
            ].index(st.session_state.audience),
        )

        st.session_state.length = st.slider(
            "Content Length",
            100,
            3000,
            st.session_state.length,
            step=100,
        )

        st.session_state.temperature = st.slider(
            "Creativity",
            0.0,
            1.0,
            st.session_state.temperature,
            step=0.1,
        )

        st.divider()

        # --------------------------------------------------
        # SESSION ANALYTICS
        # --------------------------------------------------

        st.subheader("📊 Session Analytics")

        total_messages = len(st.session_state.messages)

        total_chats = len(st.session_state.chat_history)

        generated = (
            "Yes"
            if st.session_state.generation_result
            else "No"
        )

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Messages",
                total_messages,
            )

        with col2:

            st.metric(
                "Chats",
                total_chats,
            )

        st.metric(
            "Content Generated",
            generated,
        )

        st.divider()

        st.caption("🚀 AI Content Generation Studio")
        st.caption("Version 2.0")