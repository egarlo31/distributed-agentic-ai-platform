"""Local Ollama client for LLM inference."""

from ollama import Client
from daicp.backend.prompts.loader import PromptLoader
from daicp.backend.llm.validator import LLMValidator


class OllamaEngine:
    def __init__(
            self,
            host: str = "http://127.0.0.1:11434", # Put standard host in some archive
            default_model: str = "qwen3:4b",
            timeout: int = 120
    ):

        self.__default_model = default_model
        self.__timeout = timeout
        self.__host = host

        self.__llm_validator = LLMValidator(host=self.__host)
        self.__llm_validator.validator(self.__default_model)

        self.__client = Client(host=self.__host, timeout=self.__timeout)
        self.__system = PromptLoader().decrypt()

    @property
    def model(self):
        return self.__default_model

    def generate(self, prompt: str):
        response = self.__client.generate(
            model=self.__default_model,
            prompt=prompt,
            system=self.__system)
        return response