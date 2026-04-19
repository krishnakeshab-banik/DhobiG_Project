from wardrobe.integrations.ai_strategies.gemini_strategy import GeminiStrategy
from wardrobe.integrations.ai_strategies.openai_strategy import OpenAIStrategy
from wardrobe.integrations.ai_strategies.local_llm_strategy import LocalLLMStrategy


class AIFactory:

    @staticmethod
    def get_ai_provider(provider="gemini"):

        if provider == "gemini":
            return GeminiStrategy()

        elif provider == "openai":
            return OpenAIStrategy()

        elif provider == "local":
            return LocalLLMStrategy()

        else:
            raise ValueError("Unsupported AI Provider")