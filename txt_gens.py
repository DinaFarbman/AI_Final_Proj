from dataclasses import dataclass, field
from typing import Any, Protocol

from google import genai
from dotenv import load_dotenv
#from transformers import pipeline
#TODO for later: add pip install transformers torch 

class TextGenerator(Protocol):
    def generate(self, prompt: str) -> str: ...


@dataclass
class GeminiAdapter:
    model: str = "gemini-3.5-flash-lite"
    
    _client: genai.Client = field(init=False, repr=False)

    def __post_init__(self) -> None:
        # Reads GEMINI_API_KEY (or GOOGLE_API_KEY) from the environment.
        load_dotenv()
        self._client = genai.Client()

    def generate(self, prompt: str) -> str:   
           
        response = self._client.interactions.create(
            model=self.model,
            input=prompt,
        )
        return response.output_text or ""


@dataclass
class HuggingFaceAdapter:
    model: str = "Qwen/Qwen2.5-0.5B-Instruct"
    max_new_tokens: int = 256
    _pipe: Any = field(init=False, repr=False)

    # def __post_init__(self) -> None:
        # self._pipe = pipeline(
        #     "text-generation",
        #     model=self.model,
        #     device_map="auto",
        # )

    def generate(self, prompt: str) -> str:
        # messages = [{"role": "user", "content": prompt}]
        # outputs = self._pipe(messages, max_new_tokens=self.max_new_tokens)
        # generated = outputs[0]["generated_text"]

        # # Chat pipelines return a message list; raw completion pipelines return a string.
        # if isinstance(generated, list):
        #     return generated[-1].get("content", "")
        # return str(generated)
        return "HuggingFaceAdapter is not implemented yet. "


def create_generator(backend: str, model: str | None = None) -> TextGenerator:
    if backend == "gemini":
        return GeminiAdapter(model=model or "gemini-3.5-flash-lite")
    if backend == "hf":
        return HuggingFaceAdapter(model=model or "Qwen/Qwen2.5-0.5B-Instruct")
    raise ValueError(f"Unknown backend: {backend}")


def run_task(generator: TextGenerator, prompt: str) -> str:
    return generator.generate(prompt)


#if __name__ == "__main__":
 #   gen = create_generator("gemini")
  #  print(run_task(gen, "Explain Python protocols in two sentences."))

    # Swap to local weights without changing run_task():
    # local_gen = create_generator("hf", model="google/gemma-3-1b-it")
    # print(run_task(local_gen, "Explain Python protocols in two sentences."))