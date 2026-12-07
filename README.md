
# CodeMate — Local AI Coding Assistant

## Project Overview

CodeMate is a local AI-powered coding assistant developed
for the MLOps lab assignment. It enables users to generate,
explain, and debug Python code through a customized Gradio
interface.

The application uses Qwen3.5:4b through Ollama, allowing
model inference to run locally without requiring external
AI services or API keys.

## Features

- Code generation from natural language prompts.
- Code explanation in simple language.
- Code debugging and error correction.
- Optional thinking mode.
- Adjustable temperature.
- Inference response time measurement.
- Example prompts.
- Input validation and error handling.
- Customized Gradio interface.
- FastAPI application health endpoint.

## Selected Model

| Property | Details |
|---|---|
| Model Name | qwen3.5:4b |
| Architecture | qwen35 |
| Parameters | 4.2 Billion |
| Quantization | Q4_K_M |
| Model Size | 3.3 GB |
| License | Apache 2.0 |
| Deployment | Local |
| Model Serving | Ollama |
| Context Used | 4096 tokens |

## Technologies Used

- Python 3.10.11
- Ollama
- Qwen3.5:4b
- FastAPI
- Uvicorn
- Gradio
- Requests
- Git and GitHub

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Gradio Interface]
    B --> C[Python Application]
    C --> D[Ollama REST API]
    D --> E[Qwen3.5:4b]
    E --> F[Generated Response]
    F --> B
```

FastAPI hosts the Gradio interface, while Uvicorn runs
the application server. The Python application sends
HTTP requests to the local Ollama API and displays
the generated responses.

## Project Structure

```text
CodeMate/
├── app/
│   ├── __init__.py
│   └── main.py
├── screenshots/
│   ├── 01_code_generation.png
│   ├── 02_code_explanation.png
│   ├── 03_code_debugging.png
│   ├── 04_thinking_mode.png
│   └── 05_input_validation.png
├── requirements.txt
├── test.py
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Prerequisites

Install Python 3.10 or a compatible version and Ollama.

Ollama: https://ollama.com/

### 2. Download the Model

```bash
ollama pull qwen3.5:4b
```

### 3. Create a Virtual Environment

```powershell
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Start Ollama

If Ollama is not already running:

```bash
ollama serve
```

### 6. Test the Model Connection

```bash
python test.py
```

### 7. Run the Application

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open the application in your browser:

http://127.0.0.1:8000

Application health endpoint:

http://127.0.0.1:8000/health

## Application Screenshots

### 1. Code Generation

Generates Python functions from natural language prompts.

![Code Generation](screenshots/01_code_generation.png)

### 2. Code Explanation

Explains Python code and its expected behavior.

![Code Explanation](screenshots/02_code_explanation.png)

### 3. Code Debugging

Identifies programming errors and suggests corrections.

![Code Debugging](screenshots/03_code_debugging.png)

### 4. Thinking Mode

Enables additional model reasoning for complex tasks.

![Thinking Mode](screenshots/04_thinking_mode.png)

### 5. Input Validation

Handles empty input without crashing the application.

![Input Validation](screenshots/05_input_validation.png)

## Testing Results

| Test | Status |
|---|---|
| Local model execution | Passed |
| Ollama API connection | Passed |
| Function generation | Passed |
| Code explanation | Passed |
| Code debugging | Passed |
| Thinking mode | Passed |
| Empty input validation | Passed |
| Clear interface | Passed |
| Application health endpoint | Passed |

During the initial API integration test, the model
successfully generated a prime-number checking function
in 16.60 seconds.

Response times vary depending on prompt complexity,
model settings, and available hardware resources.

## MLOps Concepts Demonstrated

- Local LLM deployment.
- Model serving through REST APIs.
- Application integration.
- Dependency version pinning.
- Inference latency measurement.
- Application health checking.
- Input validation and error handling.
- Source code version control.
- Reproducible application setup.

## Limitations

- Response time depends on local hardware resources.
- Generated code may contain inaccuracies and should
  be reviewed and tested before use.
- The application generates code but does not
  automatically execute it.
- Thinking mode may increase inference latency.

## Author

Nancy Ahmed Mohamed

Artificial Intelligence Student

Nile University

## Academic Purpose

Developed as part of the MLOps lab assignment to
demonstrate local LLM serving, deployment, and
application integration.
