
import os
import time

import requests
import gradio as gr
from fastapi import FastAPI

# Disable optional Gradio analytics
os.environ["GRADIO_ANALYTICS_ENABLED"] = "False"


# ==========================================
# 1. MODEL CONFIGURATION
# ==========================================

MODEL_NAME = "qwen3.5:4b"
OLLAMA_URL = "http://localhost:11434/api/generate"


# ==========================================
# 2. TASK INSTRUCTIONS
# ==========================================

TASK_INSTRUCTIONS = {
    "Generate Code": (
        "Generate clean, correct and readable Python code. "
        "Include comments, edge case handling, a brief "
        "explanation and example usage."
    ),

    "Explain Code": (
        "Explain the provided code in simple language. "
        "Describe its purpose, important lines, logic "
        "and expected output."
    ),

    "Debug Code": (
        "Identify the errors in the provided code. "
        "Explain why they occur, provide corrected code "
        "and explain the changes."
    )
}


# ==========================================
# 3. MODEL INFERENCE FUNCTION
# ==========================================

def generate_response(prompt, task, thinking, temperature):

    # Validate user input
    if not prompt or not prompt.strip():
        return (
            "Please enter a coding question or code.",
            "Status: Empty input"
        )

    # Build task-specific instructions
    system_prompt = (
        "You are CodeMate, a helpful local AI coding assistant. "
        "Use Markdown formatting and Python code blocks. "
        + TASK_INSTRUCTIONS[task]
    )

    # Prepare the Ollama API request
    payload = {
        "model": MODEL_NAME,
        "system": system_prompt,
        "prompt": prompt.strip(),
        "stream": False,
        "think": thinking,
        "options": {
            "temperature": float(temperature),
            "num_ctx": 4096
        }
    }

    start_time = time.perf_counter()

    try:

        # Send request to Ollama
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=300
        )

        response.raise_for_status()

        # Extract model response
        result = response.json()
        generated_text = result.get("response", "").strip()

        elapsed_time = time.perf_counter() - start_time

        if not generated_text:
            return (
                "The model returned an empty response.",
                "Status: Empty model response"
            )

        # Prepare inference information
        status = (
            f"Success | Model: {MODEL_NAME} | "
            f"Response time: {elapsed_time:.2f} seconds"
        )

        return generated_text, status

    except requests.exceptions.ConnectionError:

        return (
            "Unable to connect to Ollama. "
            "Please make sure Ollama is running.",
            "Status: Connection error"
        )

    except requests.exceptions.Timeout:

        return (
            "The model took too long to respond. "
            "Try a shorter prompt or disable thinking mode.",
            "Status: Request timeout"
        )

    except requests.exceptions.RequestException as error:

        return (
            f"An error occurred: {error}",
            "Status: Request failed"
        )


# ==========================================
# 4. CLEAR INTERFACE FUNCTION
# ==========================================

def clear_interface():

    return (
        "",
        "Generate Code",
        False,
        0.2,
        "Your generated response will appear here.",
        "Status: Ready"
    )


# ==========================================
# 5. CUSTOM INTERFACE STYLE
# ==========================================

CUSTOM_CSS = """
.gradio-container {
    max-width: 1250px !important;
    margin: auto !important;
}

#header {
    background: linear-gradient(
        135deg, #111827, #312e81
    );
    padding: 24px;
    border-radius: 16px;
    margin-bottom: 18px;
}

#header h1 {
    color: #ffffff !important;
    font-size: 38px !important;
    margin-bottom: 5px;
}

#header p {
    color: #c7d2fe !important;
}

#generate-button {
    background: #4f46e5 !important;
    color: white !important;
    font-weight: bold;
    border-radius: 10px;
}

#response-panel {
    border: 1px solid #818cf8;
    border-radius: 12px;
    padding: 18px;
    min-height: 340px;
}

#footer {
    text-align: center;
    opacity: 0.75;
    margin-top: 20px;
}
"""


# ==========================================
# 6. BUILD GRADIO INTERFACE
# ==========================================

with gr.Blocks(
    title="CodeMate - Local AI Coding Assistant",
    analytics_enabled=False
) as demo:

    # Application header
    gr.Markdown(
        """
# CodeMate

Your Local AI Coding Assistant

**Qwen3.5:4b | Local Inference | No API Key Required**
        """,
        elem_id="header"
    )

    with gr.Row():

        # -------------------------------
        # LEFT COLUMN: USER INPUT
        # -------------------------------

        with gr.Column(scale=1):

            gr.Markdown("## Your Coding Workspace")

            task = gr.Radio(
                choices=[
                    "Generate Code",
                    "Explain Code",
                    "Debug Code"
                ],
                value="Generate Code",
                label="Select Task"
            )

            prompt = gr.Textbox(
                label="Your Prompt or Code",
                placeholder=(
                    "Describe the function you want to generate "
                    "or paste your Python code here..."
                ),
                lines=10
            )

            with gr.Accordion(
                "Model Settings",
                open=True
            ):

                thinking = gr.Checkbox(
                    label="Enable Thinking Mode",
                    value=False,
                    info="Enable for more complex coding tasks."
                )

                temperature = gr.Slider(
                    minimum=0.0,
                    maximum=1.0,
                    value=0.2,
                    step=0.1,
                    label="Temperature",
                    info=(
                        "Lower values produce more "
                        "consistent responses."
                    )
                )

            with gr.Row():

                generate_button = gr.Button(
                    "Generate Response",
                    variant="primary",
                    elem_id="generate-button"
                )

                clear_button = gr.Button(
                    "Clear",
                    variant="secondary"
                )

        # -------------------------------
        # RIGHT COLUMN: MODEL OUTPUT
        # -------------------------------

        with gr.Column(scale=1):

            gr.Markdown("## AI Response")

            output = gr.Markdown(
                value=(
                    "Your generated response "
                    "will appear here."
                ),
                elem_id="response-panel"
            )

            status = gr.Textbox(
                label="Inference Information",
                value="Status: Ready",
                interactive=False
            )

    # -------------------------------
    # EXAMPLE PROMPTS
    # -------------------------------

    gr.Markdown("## Try an Example")

    gr.Examples(
        examples=[
            [
                "Write a Python function to check "
                "whether a number is prime.",
                "Generate Code"
            ],
            [
                "Write a Python function that finds "
                "the second largest unique number in a list.",
                "Generate Code"
            ],
            [
                "Explain this code:\n"
                "squares = [x**2 for x in range(5)]",
                "Explain Code"
            ],
            [
                "def divide(a, b):\n"
                "    return a / b\n\n"
                "Fix the division by zero problem.",
                "Debug Code"
            ]
        ],
        inputs=[prompt, task]
    )

    # -------------------------------
    # BUTTON EVENTS
    # -------------------------------

    generate_button.click(
        fn=generate_response,
        inputs=[
            prompt,
            task,
            thinking,
            temperature
        ],
        outputs=[output, status]
    )

    clear_button.click(
        fn=clear_interface,
        inputs=[],
        outputs=[
            prompt,
            task,
            thinking,
            temperature,
            output,
            status
        ]
    )

    gr.Markdown(
        """
**CodeMate** | MLOps Lab Assignment

Powered by Qwen3.5, Ollama, FastAPI and Gradio.
        """,
        elem_id="footer"
    )


# ==========================================
# 7. FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="CodeMate",
    description="A local AI coding assistant",
    version="1.0.0"
)


@app.get("/health")
def health_check():

    return {
        "status": "running",
        "model": MODEL_NAME
    }


# Mount the Gradio interface onto FastAPI
app = gr.mount_gradio_app(
    app,
    demo,
    path="/",
    theme=gr.themes.Soft(
        primary_hue="indigo",
        secondary_hue="slate"
    ),
    css=CUSTOM_CSS
)
