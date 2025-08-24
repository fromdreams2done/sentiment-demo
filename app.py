import gradio as gr
from transformers import pipeline

# Load a tiny, ready-to-use sentiment model
analyzer = pipeline("sentiment-analysis")

def analyze(text: str) -> str:
    text = text.strip()
    if not text:
        return "Please type something above."
    result = analyzer(text)[0]
    label = result["label"]
    score = round(float(result["score"]), 4)
    return f"{label} ({score})"

demo = gr.Interface(
    fn=analyze,
    inputs="text",
    outputs="text",
    title="Simple Sentiment App",
    description="Type a sentence and get a quick sentiment label."
)

if __name__ == "__main__":
    demo.launch()
