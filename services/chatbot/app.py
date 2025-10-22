from fastapi import FastAPI
import gradio as gr

app = FastAPI()

def simple_agent(question: str):
    # placeholder logic; replace with real model call later
    return "Quick answer: " + question[::-1]

def serve_gradio():
    iface = gr.Interface(
        fn=simple_agent,
        inputs="text",
        outputs="text",
        title="DevMahnX Quick Agent",
        description="Demo placeholder – replace with open-model call."
    )
    iface.launch(server_name="0.0.0.0", server_port=7860, share=False)

if __name__ == "__main__":
    serve_gradio()
