
import streamlit as st

from main import ChatBot

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="YouTube RAG Chatbot",
    page_icon="🎥",
    layout="wide"
)

# ---------------- SESSION STATE ----------------

if "chatbot" not in st.session_state:
    st.session_state.chatbot = ChatBot()

if "video_processed" not in st.session_state:
    st.session_state.video_processed = False

if "messages" not in st.session_state:
    st.session_state.messages = []

if "processing" not in st.session_state:
    st.session_state.processing = False


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("🎥 YouTube RAG")

    st.markdown("### Process a YouTube Video")

    video_url = st.text_input(
        "Enter YouTube Video URL",
        placeholder="https://www.youtube.com/watch?v=..."
    )

    if st.button("🚀 Process Video", use_container_width=True):

        if not video_url.strip():
            st.warning("Please enter a YouTube URL.")

        else:
            try:
                with st.spinner("Extracting transcript and creating embeddings..."):

                    st.session_state.chatbot.process_youtube_video(
                        video_url
                    )

                st.session_state.video_processed = True
                st.session_state.messages = []

                st.success("Video processed successfully!")

            except Exception as e:
                st.error(f"Error processing video: {e}")

    st.divider()

    if st.session_state.video_processed:
        st.success("Video ready for questions")

    else:
        st.info("Process a video to start chatting.")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# ---------------- MAIN CHAT UI ----------------

st.title("🎬 Chat with YouTube Videos")

st.caption(
    "Ask questions and get answers based on the video transcript."
)

if not st.session_state.video_processed:

    st.info(
        "👈 Enter a YouTube video URL in the sidebar "
        "and click Process Video to get started."
    )

else:

    # Display previous messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # User input
    user_input = st.chat_input("Ask something about the video...")

    if user_input:

        # Display user message
        st.session_state.messages.append(
            {"role": "user", "content": user_input}
        )

        with st.chat_message("user"):
            st.markdown(user_input)

        # Generate chatbot response
        with st.chat_message("assistant"):

            with st.spinner("Searching relevant transcript chunks..."):

                try:
                    response = st.session_state.chatbot.chat(user_input)

                    st.markdown(response)

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": response
                        }
                    )

                except Exception as e:
                    st.error(f"Something went wrong: {e}")
