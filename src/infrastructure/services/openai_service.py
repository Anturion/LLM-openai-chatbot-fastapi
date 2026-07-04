import os
from openai import AsyncOpenAI, RateLimitError, APITimeoutError
from src.application.interfaces.llm_service import LLMService
from src.domain.exceptions.custom_exceptions import RateLimitException, APITimeoutException, LLMServiceException
from src.infrastructure.logger import logger

class OpenAIService(LLMService):
    """Concrete implementation of LLMService using the OpenAI API."""
    
    def __init__(self, api_key: str, model: str, temperature: float, max_tokens: int, system_prompt: str):
        """Initializes the OpenAI service with the necessary configuration.
        
        Args:
            api_key (str): The OpenAI API key.
            model (str): The model to use (e.g., 'gpt-3.5-turbo').
            temperature (float): The sampling temperature.
            max_tokens (int): The maximum number of tokens to generate.
            system_prompt (str): The system prompt for contextualizing the LLM.
        """
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.system_prompt = system_prompt
        
        self.client = AsyncOpenAI(api_key=api_key)

    async def generate_response(self, question: str) -> str:
        """Generates a response from the OpenAI API based on the user question.
        
        Args:
            question (str): The user's input question.
            
        Returns:
            str: The generated text response.
            
        Raises:
            RateLimitException: If the OpenAI rate limit is exceeded.
            APITimeoutException: If the request to the OpenAI API times out.
            LLMServiceException: If an unexpected error occurs during the API call.
        """
        try:
            logger.info(f"Sending request to OpenAI using model: {self.model}")
            response = await self.client.chat.completions.create(
                model=self.model,
                temperature=self.temperature,
                max_tokens=self.max_tokens,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": question}
                ]
            )
            logger.info("Received successful response from OpenAI")
            return response.choices[0].message.content
            
        except RateLimitError:
            logger.warning("OpenAI rate limit exceeded")
            raise RateLimitException()
        except APITimeoutError:
            logger.error("OpenAI API timeout")
            raise APITimeoutException()
        except Exception as e:
            logger.error(f"Unexpected error in OpenAI service: {e}")
            raise LLMServiceException(str(e))
