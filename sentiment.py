from urllib import response
from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def analyze_sentiment(review):
    prompt = f"""
You are a sentiment analysis model. Classify the sentiment of this Amazon review as Positive, Negative, or Neutral.
Review: "{review}"
Answer only with one label."""
    
    resp = client.chat.completions.create(model ="openai/gpt-oss-20b",
                                              messages=[{"role": "user","content":prompt}],
                                             temperature=0)
    return resp.choices[0].message.content.strip()