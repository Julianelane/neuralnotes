from transformers import pipeline

summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

def summarize_note(note):
    result = summarizer(note, max_length=30, min_length=5, do_sample=False)
    return result[0]["summary_text"]
