# LLM Client

`OllamaClient` provides the interface for local model inference via the Ollama API (`[http://127.0.0.1:11434](http://127.0.0.1:11434)`).

## Basic Usage

```python
from daicp.backend.llm.ollama_client import OllamaClient

client = OllamaClient()
response = client.generate(prompt="Respond with only the word: OK")

# Access the generated text from the Ollama response object
print(response.response)

```

## Configuration & Validation

* **Default Model:** `qwen3:4b`.
* **Timeout:** `120` seconds.
* **Model Validation:** When loading or instantiating `OllamaClient`, `LLMValidator` automatically checks if the model is installed locally. If missing, it initiates a download via `client.pull()`.
* **System Prompts:** System prompts are decrypted directly into memory using `PromptLoader().decrypt()`.

## Error Handling

Ollama must be running locally (`127.0.0.1:11434`).

* Transport errors, timeouts, or API failures raise `ollama.ResponseError` exceptions.
* If automatic model installation fails during validation, `LLMValidator` raises a `RuntimeError`.

HTTP Contract Reference: [Ollama Generate API](https://docs.ollama.com/api/generate).