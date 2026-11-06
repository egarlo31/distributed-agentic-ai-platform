"""Validate the availability of local Ollama models."""

from ollama import Client


class LLMValidator:
    """Validate and install local Ollama models."""
    def __init__(self, host: str = "http://127.0.0.1:11434"):
        self.__client = Client(host=host)

    def validator(self, model: str) -> bool:
        """Check whether a model exists and download it if missing."""
        if not model.strip():
            raise ValueError("Model name cannot be empty.")

        models = self.__client.list()
        installed = [item.model for item in models.models]

        if model in installed:
            print(f"Model '{model}' is installed.")
            return True
        else:
            print(f"Model '{model}' is missing. Downloading...")
            self.__client.pull(model)

            models = self.__client.list()
            installed = [item.model for item in models.models]

            if model not in installed:
                raise RuntimeError("Model installation failed.")

            print(f"Model '{model}' installed successfully.")
            return True