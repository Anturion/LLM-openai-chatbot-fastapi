from src.domain.entities.chat import ChatRequest, ChatResponse
from src.domain.exceptions.custom_exceptions import EmptyInputException
from src.application.interfaces.llm_service import LLMService
from src.infrastructure.logger import logger

class GenerateAnswerUseCase:
    """Use case for generating answers to user questions via an LLM service."""
    
    def __init__(self, llm_service: LLMService):
        """Initializes the GenerateAnswerUseCase.
        
        Args:
            llm_service (LLMService): An implementation of the LLM service interface.
        """
        self.llm_service = llm_service

    async def execute(self, request: ChatRequest) -> ChatResponse:
        """Executes the use case to generate a response.
        
        Args:
            request (ChatRequest): The domain request containing the user's question.
            
        Returns:
            ChatResponse: The domain response containing the generated answer.
            
        Raises:
            EmptyInputException: If the provided question is empty or blank.
        """
        logger.info("Executing GenerateAnswerUseCase")
        question = request.question.strip()
        
        if not question:
            logger.warning("GenerateAnswerUseCase aborted due to empty question")
            raise EmptyInputException()
            
        logger.info(f"Calling LLM service with question: {question}")
        answer = await self.llm_service.generate_response(question)
        logger.info("LLM service returned response")
        
        return ChatResponse(answer=answer)
