"""
Simple market analysis tool using Llama3:8b locally
"""

import streamlit as st
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3:8b"


def analyze_market(product):
    """Call Llama3 to analyze market trends for a product"""
    prompt = f"Analyze market trends and opportunities for {product}. Be concise."
    payload = {"model": MODEL_NAME, "prompt": prompt, "stream": False}

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=60)
        return response.json().get("response", "Error generating response")
    except Exception:
        return "Error: Make sure Ollama is running (ollama serve)"


# Simple UI
st.title("Market Analysis")
product = st.text_input("Product to analyze", placeholder="e.g., Electric vehicles")

if st.button("Analyze"):
    if product:
        with st.spinner("Analyzing..."):
            result = analyze_market(product)
            st.write(result)
    else:
        st.warning("Enter a product name")
