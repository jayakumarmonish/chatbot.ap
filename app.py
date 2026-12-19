
import gradio as gr
from assistant import generate_answer

# --------------------------------
# AI RESPONSE FUNCTION
# --------------------------------

def chatbot_response(message, history):

    if not message.strip():
        return "", history

    try:
        answer = generate_answer(message)

        history = history + [
            {"role": "user", "content": message},
            {"role": "assistant", "content": str(answer)}
        ]

        return "", history

    except Exception as error:
        history = history + [
            {"role": "user", "content": message},
            {"role": "assistant", "content": f"Error: {error}"}
        ]

        return "", history


# --------------------------------
# WEBSITE CSS DESIGN
# --------------------------------

custom_css = """

.gradio-container {
    max-width: 1500px !important;
    background: #f5f3ff !important;
    font-family: 'Segoe UI', sans-serif !important;
}

#main-header {
    text-align: center;
    padding: 35px 15px 25px;
    background: linear-gradient(120deg, #e0e7ff, #f5f3ff, #dbeafe);
    border-radius: 22px;
    margin-bottom: 18px;
}

#main-header h1 {
    font-size: 38px;
    font-weight: 800;
    color: #312e81;
    margin-bottom: 10px;
}

#main-header p {
    font-size: 17px;
    color: #6366a0;
}

#sidebar {
    background: linear-gradient(180deg, #312e81, #4f46e5);
    border-radius: 20px;
    padding: 25px;
    color: white;
    min-height: 650px;
}

#sidebar h2 {
    color: white;
    text-align: center;
    font-size: 25px;
}

#sidebar p {
    color: #e0e7ff;
    text-align: center;
}

#chat-area {
    background: white;
    border: 1px solid #ddd6fe;
    border-radius: 20px;
    padding: 15px;
}

#chatbot {
    border-radius: 15px;
}

#message-box textarea {
    border-radius: 15px !important;
    border: 2px solid #c4b5fd !important;
}

#send-button {
    background: linear-gradient(120deg, #6366f1, #8b5cf6) !important;
    color: white !important;
    border-radius: 12px !important;
    font-weight: bold !important;
}

#footer {
    text-align: center;
    color: #6366a0;
    padding: 20px;
    font-size: 14px;
}

button {
    transition: 0.2s ease !important;
}

button:hover {
    transform: translateY(-2px);
}

footer {
    display: none !important;
}

"""


# --------------------------------
# WEBSITE LAYOUT
# --------------------------------

with gr.Blocks(
    theme=gr.themes.Soft(
        primary_hue="violet",
        secondary_hue="blue"
    ),
    css=custom_css,
    title="Personal AI SLM"
) as demo:

    with gr.Row():

        # LEFT SIDEBAR
        with gr.Column(
            scale=1,
            min_width=220
        ):

            gr.HTML("""
            <div id="sidebar">

                <div style="text-align:center;font-size:65px;">
                    🤖
                </div>

                <h2>PERSONAL AI SLM</h2>

                <p>Your Own AI Assistant</p>

                <hr>

                <h3>💬 Chat Assistant</h3>

                <p>Ask questions about yourself.</p>

                <hr>

                <h3>🧠 AI Model</h3>

                <p>Powered by Qwen</p>

                <hr>

                <h3>⚡ System Status</h3>

                <p>🟢 Running Locally</p>

                <hr>

                <p style="font-size:12px;">
                    Personal AI Assistant
                    <br>
                    Built with Python & Gradio
                </p>

            </div>
            """)

        # MAIN WEBSITE
        with gr.Column(
            scale=4,
            min_width=400
        ):

            # HEADER
            gr.HTML("""
            <div id="main-header">

                <h1>👋 Hello! Welcome</h1>

                <h2 style="color:#4f46e5;">
                    I'm Your Personal AI Assistant
                </h2>

                <p>
                    Ask me anything about yourself.
                    I'm here to help!
                </p>

            </div>
            """)

            # SUGGESTED QUESTIONS
            gr.Markdown("### ✨ Try asking me")

            with gr.Row():

                name_btn = gr.Button("💡 What is my name?")
                skills_btn = gr.Button("⭐ What are my skills?")

            with gr.Row():

                education_btn = gr.Button("🎓 My education")
                about_btn = gr.Button("👤 About me")

            # CHAT WINDOW
            with gr.Column(elem_id="chat-area"):

                chatbot = gr.Chatbot(
                    type="messages",
                    height=480,
                    show_label=False,
                    placeholder="Your conversation will appear here..."
                )

                with gr.Row():

                    message = gr.Textbox(
                        placeholder="Type your message here...",
                        show_label=False,
                        lines=1,
                        scale=5,
                        elem_id="message-box"
                    )

                    send_btn = gr.Button(
                        "➤ Send",
                        scale=1,
                        variant="primary",
                        elem_id="send-button"
                    )

                clear_btn = gr.Button(
                    "🗑️ Clear Conversation",
                    variant="secondary"
                )

            # FOOTER
            gr.HTML("""
            <div id="footer">
                ❤️ Your Personal AI SLM |
                Powered by Qwen |
                Built with Gradio
            </div>
            """)

            # BUTTON ACTIONS
            message.submit(
                chatbot_response,
                inputs=[message, chatbot],
                outputs=[message, chatbot]
            )

            send_btn.click(
                chatbot_response,
                inputs=[message, chatbot],
                outputs=[message, chatbot]
            )

            clear_btn.click(
                lambda: ([], ""),
                outputs=[chatbot, message]
            )

            name_btn.click(
                lambda: "What is my name?",
                outputs=message
            )

            skills_btn.click(
                lambda: "What are my skills?",
                outputs=message
            )

            education_btn.click(
                lambda: "Tell me about my education.",
                outputs=message
            )

            about_btn.click(
                lambda: "Tell me about myself.",
                outputs=message
            )


# --------------------------------
# START LOCAL WEBSITE
# --------------------------------

if __name__ == "__main__":

    demo.launch(
        server_name="127.0.0.1",
        server_port=7861,
        share=False,
        inbrowser=True
    )
