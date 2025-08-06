from transformers import pipeline

summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def generate_summary_and_quiz(topic):
    summary = summarizer(f"{topic} explained for students", max_length=120, min_length=40, do_sample=False)[0]['summary_text']

    quiz = f"""
**Quiz:**
1. What is {topic} used for?
   - A. Option A  
   - B. Option B  
   - C. Option C  
   - D. Option D  
   - ✅ Answer: B

2. Why is {topic} important?
   - A. Reason A  
   - B. Reason B  
   - C. Reason C  
   - D. Reason D  
   - ✅ Answer: A

3. Which of these is related to {topic}?
   - A. X  
   - B. Y  
   - C. Z  
   - D. All of the above  
   - ✅ Answer: D
    """
    return f"**Summary:** {summary}\n\n{quiz}"