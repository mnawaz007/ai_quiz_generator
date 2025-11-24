import pdfplumber
from typing import List, Tuple
import re
from collections import Counter

def extract_text_from_pdf(filepath: str) -> str:
    """Extracts all text from a PDF file."""
    text = ""
    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            text += page.extract_text() if page.extract_text() else ""
    return text

def extract_text_from_txt(filepath: str) -> str:
    """Extracts all text from a TXT file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def extract_text_from_file(filepath: str) -> str:
    """
    Extracts text from a given file based on its extension.
    Supports .pdf and .txt files.
    """
    if filepath.lower().endswith('.pdf'):
        return extract_text_from_pdf(filepath)
    elif filepath.lower().endswith('.txt'):
        return extract_text_from_txt(filepath)
    else:
        raise ValueError(f"Unsupported file type: {filepath}. Only .pdf and .txt are supported.")

def remove_common_headers_footers(text: str) -> str:
    """
    Removes common header/footer patterns from text.
    This is a heuristic-based approach. It looks for short, repetitive lines
    at the beginning/end of what might be considered 'pages' (blocks of text).
    """
    lines = text.split('\n')
    cleaned_lines = []
    
    line_counts = {}
    for line in lines:
        stripped_line = line.strip()
        if stripped_line:
            line_counts[stripped_line] = line_counts.get(stripped_line, 0) + 1
    
    potential_hf = [
        line for line, count in line_counts.items() 
        if count > len(lines) / 10 and len(line) < 100 
    ]

    for line in lines:
        if line.strip() not in potential_hf:
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines)

def remove_duplicate_sentences(text: str) -> str:
    """
    Removes duplicate sentences from the text while preserving order.
    Uses a more robust sentence tokenization and checks for exact duplicates.
    """
    sentences = re.split(r'(?<=[.!?])\s+', text)
    
    seen_sentences = set()
    unique_sentences = []
    
    for sentence in sentences:
        stripped_sentence = sentence.strip()
        if stripped_sentence and stripped_sentence not in seen_sentences:
            unique_sentences.append(sentence)
            seen_sentences.add(stripped_sentence)
            
    return " ".join(unique_sentences)

def identify_topics(text: str, num_topics: int = 3) -> List[str]:
    """
    Identifies key topics from the text using a simple rule-based approach
    (most frequent non-stopwords nouns/noun phrases).
    This is a basic implementation and can be greatly enhanced with NLP libraries.
    """
    # Simple tokenization and lowercasing
    words = re.findall(r'\b\w+\b', text.lower())
    
    # Remove common English stopwords (a very basic list)
    stopwords = set([
        "the", "a", "an", "is", "are", "was", "were", "be", "been", "being",
        "to", "of", "and", "or", "in", "on", "at", "for", "with", "as", "by",
        "from", "up", "out", "into", "over", "under", "down", "then", "now",
        "this", "that", "these", "those", "he", "she", "it", "we", "you", "they",
        "him", "her", "us", "them", "my", "your", "his", "her", "its", "our", "their",
        "what", "where", "when", "why", "how", "all", "any", "both", "each", "few",
        "more", "most", "other", "some", "such", "no", "nor", "not", "only", "own",
        "same", "so", "than", "too", "very", "s", "t", "can", "will", "just", "don",
        "should", "now", "d", "ll", "m", "o", "re", "ve", "y", "ain", "aren", "couldn",
        "didn", "doesn", "hadn", "hasn", "haven", "isn", "ma", "mightn", "mustn", "needn",
        "shan", "shouldn", "wasn", "weren", "won", "wouldn"
    ])
    
    filtered_words = [word for word in words if word not in stopwords and len(word) > 2]
    
    # Count word frequencies
    word_counts = Counter(filtered_words)
    
    # Get the most common words as topics
    most_common = word_counts.most_common(num_topics)
    
    return [word for word, count in most_common]
