
import requests
import time

# Local model configuration
API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen3.5:4b"

# Test prompt
prompt = """
Write a Python function that checks whether a number is prime.
Include a brief explanation and example usage.
"""

# Request configuration
payload = {
    "model": MODEL_NAME,
    "prompt": prompt,
    "stream": False,
    "think": False,
    "options": {
        "temperature": 0.2,
        "num_ctx": 4096
    }
}

print("Testing the local Ollama model...")
print(f"Model: {MODEL_NAME}")

start_time = time.perf_counter()

try:
    response = requests.post(
        API_URL,
        json=payload,
        timeout=300
    )

    response.raise_for_status()

    result = response.json()
    elapsed_time = time.perf_counter() - start_time

    print("\nConnection successful!")
    print("\nGenerated response:")
    print("-" * 50)
    print(result["response"])
    print("-" * 50)
    print(f"Response time: {elapsed_time:.2f} seconds")

except requests.exceptions.ConnectionError:
    print("Connection failed. Make sure Ollama is running.")

except requests.exceptions.Timeout:
    print("The model took too long to respond.")

except requests.exceptions.RequestException as error:
    print(f"Request failed: {error}")
