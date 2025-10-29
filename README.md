# 😀 Mood2Emoji Detector

A kid-safe sentiment analysis web app that helps students aged 12-16 understand how computers can detect emotions in text. Built with Python, Streamlit, and TextBlob.

## 🎯 What This Project Does

The Mood2Emoji Detector takes a sentence as input and returns:
- **An emoji** (😀 happy, 😐 neutral, or 😞 sad)
- **A simple explanation** of why the text has that mood
- **A mood score** showing the intensity of emotion (-1 to +1)

### Educational Value

Students learn:
1. **Text Processing**: How computers read and analyze human language
2. **Sentiment Analysis**: The concept of measuring emotions in text
3. **Conditional Logic**: How if-else statements make decisions
4. **Python Programming**: Real-world application of Python libraries
5. **User Safety**: Importance of content filtering in apps

## 🚀 Setup and Run Instructions

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/firstname-lastname-mood2emoji.git
   cd firstname-lastname-mood2emoji
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Download TextBlob corpora** (first-time only)
   ```bash
   python -m textblob.download_corpora
   ```

4. **Run the app**
   ```bash
   streamlit run app.py
   ```

5. **Open in browser**
   - The app automatically opens at `http://localhost:8501`
   - If not, copy the URL from terminal

## 📚 How to Teach This in 60 Minutes

### Lesson Structure (See lesson_plan.pdf for details)

**Phase 1: Introduction (10 min)**
- Demo the working app
- Discuss: "How do you think computers understand emotions?"
- Show examples of happy, sad, and neutral sentences

**Phase 2: Explore the Code (15 min)**
- Walk through `app.py` line by line
- Explain TextBlob's polarity scores
- Demonstrate the bad word filter

**Phase 3: Hands-On Experimentation (20 min)**
- Students test different sentences
- Record observations in a table
- Predict scores before revealing results

**Phase 4: Customization Challenge (10 min)**
- Modify the polarity thresholds
- Add new emojis (😡 angry, 😂 laughing)
- Change the bad words list

**Phase 5: Reflection & Discussion (5 min)**
- What did they learn?
- Real-world applications (social media monitoring, customer service)
- Limitations of sentiment analysis

### Key Teaching Moments

1. **When explaining polarity**: Use a number line visual (-1 to +1)
2. **When discussing filters**: Connect to online safety concepts
3. **When students see neutral results**: Explain limitations of AI
4. **When code doesn't work**: Use it as a debugging lesson

## 🧠 How Kids Learn From This

### Computational Thinking Skills
- **Decomposition**: Breaking down "emotion detection" into steps
- **Pattern Recognition**: Noticing positive vs negative word patterns
- **Abstraction**: Understanding sentiment as a numerical score
- **Algorithm Design**: Creating rules for classification

### Programming Concepts
- **Variables**: Storing text, scores, and emojis
- **Functions**: Reusable code blocks (`analyze_mood()`)
- **Conditionals**: If-else logic for classification
- **Libraries**: Using pre-built tools (TextBlob, Streamlit)

### Real-World Connections
- Social media platforms detecting harmful content
- Customer service bots understanding complaints
- Mental health apps tracking mood in journal entries
- Email filters sorting urgent messages

## ⚠️ Known Limitations

### Technical Limitations
1. **Simple Sentiment Model**: TextBlob uses basic polarity scoring, not advanced NLP
   - Doesn't understand sarcasm ("Oh great, more homework!" seems positive)
   - Misses context ("I'm sick of candy" vs "I'm sick")
   
2. **Limited Vocabulary**: Only detects common positive/negative words
   - Slang and internet language may not be recognized
   - Language-specific: Only works with English text

3. **No Emoji/Punctuation Analysis**: 
   - "!!!" or "😭" don't affect the score
   - Only analyzes actual words

### Safety Limitations
1. **Basic Bad Word Filter**: 
   - Can be circumvented with creative spelling
   - May need updating based on emerging slang
   
2. **No User Authentication**: 
   - Anyone can access the app
   - No logging of inappropriate attempts

### Educational Trade-offs
1. **Simplified Explanation**: 
   - Doesn't cover complex NLP techniques
   - Polarity calculation is shown but not deeply explained

2. **Single Language Support**: 
   - Only English is supported
   - Multilingual students can't test their native language

## 🔧 Technical Details

### How TextBlob Sentiment Analysis Works

1. **Tokenization**: Splits text into words
2. **Dictionary Lookup**: Each word has a pre-assigned polarity
3. **Averaging**: Combines all word polarities into one score
4. **Normalization**: Final score between -1 (negative) and +1 (positive)

Example:
```
"I love sunny days!" 
→ [I: 0.0, love: 0.5, sunny: 0.4, days: 0.0]
→ Average: (0.0 + 0.5 + 0.4 + 0.0) / 4 = 0.225
→ Polarity: 0.23 → Happy 😀
```

### Architecture Diagram
```
User Input → Safety Filter → TextBlob Analysis → Classification → Output
     ↓             ↓               ↓                  ↓            ↓
  "I'm happy"  No bad words   Polarity: +0.5      Happy 😀    Display
```
