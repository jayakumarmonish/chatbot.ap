
import gradio as gr
from assistant import generate_answer

def chatbot(message, history):
    if not message.strip():
        return "Please enter a question."

    answer = generate_answer(message)
    return answer

demo = gr.ChatInterface(
    fn=chatbot,
    title="My Personal AI Assistant",
    description="Chat with my Personal AI Model",
)

if __name__ == "__main__":
    demo.launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False
    )
