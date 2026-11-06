from daicp.backend.llm.ollama_client import OllamaClient

llm = OllamaClient()
response = llm.generate("Responde únicamente con la palabra: OK")
print(response.response)