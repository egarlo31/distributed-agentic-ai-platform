from daicp.backend.llm.ollama_client import OllamaEngine

llm = OllamaEngine()
response = llm.generate("Responde únicamente con la palabra: OK")
response_role = llm.generate("Dime en una frase cual es tu rol.")
print(response.response)
print(response_role.response)