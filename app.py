import streamlit as st
from answer_generation import generate_answer  # Import our main function

# Page config
st.set_page_config(page_title="VideoQuery", page_icon="🎬", layout="centered")

# Title and description
st.title("🎬 VideoQuery")
st.markdown("Paste a YouTube video link and ask questions about its content!")

# Inputs
video_url = st.text_input("**YouTube Video URL**", placeholder="https://www.youtube.com/watch?v=...")
user_question = st.text_input("**Your Question**", placeholder="e.g., Can you summarize the key points of this video?")

# Button to trigger the process
if st.button("Get Answer", type="primary"):
    if not video_url or not user_question:
        st.warning("Please provide both a video URL and a question.")
    else:
        # Display a spinner while processing
        with st.spinner("Fetching transcript, analyzing content, and generating answer..."):
            try:
                answer = generate_answer(video_url, user_question)
                st.success("Answer Found!")
                st.markdown("### Answer:")
                st.write(answer)
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")