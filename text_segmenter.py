import nltk

def segment_text(text):
    sentences = nltk.sent_tokenize(text)
    
    # Ensure at least 3 scenes
    if len(sentences) < 3:
        return sentences
    
    return sentences[:5]