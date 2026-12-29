import pandas as pd
import streamlit as st
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()


def classify(text):
    """Return a label and a score from -1 (negative) to +1 (positive)."""
    score = analyzer.polarity_scores(text)["compound"]
    if score >= 0.05:
        return "Positive", score
    if score <= -0.05:
        return "Negative", score
    return "Neutral", score


st.title("Product Review Sentiment Analyser")
st.write("Paste one review per line, then click Analyse.")

reviews = st.text_area("Reviews", height=200)

if st.button("Analyse"):
    lines = [line.strip() for line in reviews.splitlines() if line.strip()]
    if not lines:
        st.warning("Please enter at least one review.")
    else:
        rows = []
        for line in lines:
            label, score = classify(line)
            rows.append({"Review": line, "Sentiment": label, "Score": score})
        results = pd.DataFrame(rows)
        st.dataframe(results, hide_index=True)
        st.bar_chart(results["Sentiment"].value_counts())
