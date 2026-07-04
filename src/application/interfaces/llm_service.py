from abc import ABC, abstractmethod

class LLMService(ABC):
    """Abstract base class defining the contract for LLM services."""
    
    @abstractmethod
    async def generate_response(self, question: str) -> str:
        """Generates a response from the LLM based on the user question.
        
        Args:
            question (str): The user's input question.
            
        Returns:
            str: The generated answer from the language model.
            
        Raises:
            NotImplementedError: If the method is not implemented by a subclass.
        """
        pass
