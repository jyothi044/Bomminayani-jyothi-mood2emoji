import streamlit as st
from textblob import TextBlob
import re

# Bad words filter (kid-safe)
BAD_WORDS = [
    'hate', 'stupid', 'dumb', 'idiot', 'kill', 'die', 'damn', 'hell',
    'crap', 'suck', 'ugly', 'loser', 'shut up'
]

def contains_bad_words(text):
    """Check if text contains inappropriate words"""
    text_lower = text.lower()
    for word in BAD_WORDS:
        if word in text_lower:
            return True
    return False

def analyze_mood(text):
    """
    Analyze text mood using TextBlob sentiment analysis
    Returns: (emoji, explanation, polarity_score)
    """
    if not text or len(text.strip()) < 2:
        return "😐", "Please write a sentence first!", 0.0
    
    # Safety check
    if contains_bad_words(text):
        return "😐", "Let's keep our words kind and friendly!", 0.0
    
    # Analyze sentiment using TextBlob
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    
    # Classify mood based on polarity score
    if polarity > 0.1:
        emoji = "😀"
        explanation = "Sounds happy! Positive words detected."
    elif polarity < -0.1:
        emoji = "😞"
        explanation = "Sounds sad or negative. Everything okay?"
    else:
        emoji = "😐"
        explanation = "Sounds neutral or calm."
    
    return emoji, explanation, polarity

def show_teacher_mode():
    """Display educational diagram for teachers"""
    st.markdown("---")
    st.subheader("🎓 Teacher Mode: How It Works")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **Step 1: Input Processing**
        - Student types a sentence
        - Check for bad words (safety filter)
        - Clean and prepare text
        
        **Step 2: Sentiment Analysis**
        - TextBlob analyzes word meanings
        - Calculates polarity score (-1 to +1)
        - Negative = sad, Positive = happy
        
        **Step 3: Mood Classification**
        - Score > 0.1 → Happy 😀
        - Score < -0.1 → Sad 😞
        - Otherwise → Neutral 😐
        """)
    
    with col2:
        st.markdown("""
        **Key Concepts Students Learn:**
        - Text processing basics
        - Sentiment analysis
        - If-else logic
        - Python libraries
        - User input validation
        
        **Vocabulary:**
        - **Polarity**: How positive or negative text is
        - **Sentiment**: The emotion in text
        - **Filter**: Removes unwanted content
        - **API**: Tool that does a specific job
        """)
    
    st.info("💡 **Teaching Tip**: Have students try extreme sentences like 'I love ice cream!' vs 'I hate homework' to see clear differences in polarity scores.")

# App Configuration
st.set_page_config(
    page_title="Mood2Emoji Detector",
    page_icon="😀",
    layout="centered"
)

# Header
st.title("😀 Mood2Emoji Detector")
st.markdown("**Discover the emotion in your sentences!**")
st.markdown("Type a sentence below and watch the magic happen ✨")

# Main Input
text_input = st.text_area(
    "Enter your sentence here:",
    placeholder="Example: I had an amazing day at school!",
    height=100,
    max_chars=280
)

# Analyze Button
if st.button("🔍 Detect Mood", type="primary"):
    if text_input:
        emoji, explanation, score = analyze_mood(text_input)
        
        # Display Result
        st.markdown("---")
        col1, col2 = st.columns([1, 3])
        
        with col1:
            st.markdown(f"<h1 style='text-align: center; font-size: 80px;'>{emoji}</h1>", 
                       unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"### {explanation}")
            st.metric("Mood Score", f"{score:.2f}", 
                     help="Range: -1 (very negative) to +1 (very positive)")
        
        # Show polarity bar
        st.progress((score + 1) / 2)  # Convert -1 to 1 range to 0 to 1
        
    else:
        st.warning("⚠️ Please enter a sentence to analyze!")

# Examples Section
with st.expander("📝 Try These Examples"):
    st.markdown("""
    **Happy Sentences:**
    - I love learning new things!
    - Today was absolutely wonderful!
    - I'm so excited for the weekend!
    
    **Sad Sentences:**
    - I feel lonely and tired.
    - This is really disappointing.
    - I lost my favorite book.
    
    **Neutral Sentences:**
    - I went to the store.
    - The sky is blue today.
    - Math class is at 2pm.
    """)

# Teacher Mode Toggle
st.markdown("---")
teacher_mode = st.checkbox("🎓 Enable Teacher Mode (See How It Works)")

if teacher_mode:
    show_teacher_mode()
