import gradio as gr
from mood_meter import analysis, classify, mood_score

COLORS = {"postive": "lightgreen", "negative": "salmon"}

def check(review):

    pieces = []
    for word, points in analysis(review):
        if points > 0:
            label = "postive"
        elif points < 0:
            label = "negative"
        else:
            label = None
        pieces.append((word + " ", label))
    return classify(review), mood_score(review), pieces

demo = gr.Interface(
    fn=check,
    inputs = gr.Textbox(lines=3, label = "Add a review"),
    outputs = [
        gr.Textbox(label="Mood"),
        gr.Number(label="Mood score"),
        gr.HighlightedText(label="Which words decided it?", color_map=COLORS),
    ],
)

if __name__ == "__main__":
    demo.launch()