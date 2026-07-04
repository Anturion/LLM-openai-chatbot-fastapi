from fastapi import APIRouter, HTTPException, status
from src.presentation.schemas.chat_schemas import ChatRequestSchema, ChatResponseSchema
from src.application.use_cases.generate_answer_use_case import GenerateAnswerUseCase
from src.di.deps import UseCaseDep
from src.domain.entities.chat import ChatRequest
from src.domain.exceptions.custom_exceptions import (
    EmptyInputException, RateLimitException, APITimeoutException, LLMServiceException
)
from src.infrastructure.logger import logger

router = APIRouter()

@router.post("/chat", response_model=ChatResponseSchema, status_code=status.HTTP_200_OK)
async def chat_endpoint(
    request: ChatRequestSchema, 
    use_case: UseCaseDep
):
    """Processes a user question and returns the generated answer.
    
    Args:
        request (ChatRequestSchema): The request body containing the user's question.
        use_case (GenerateAnswerUseCase): The injected use case to process the chat request.
        
    Returns:
        ChatResponseSchema: The response containing the generated answer.
        
    Raises:
        HTTPException: If the input is empty (400).
        HTTPException: If the rate limit is exceeded (429).
        HTTPException: If the LLM API times out (504).
        HTTPException: If there is an internal LLM service error or unexpected error (500).
    """
    try:
        logger.info(f"Received chat request: {request.question}")
        domain_request = ChatRequest(question=request.question)
        response = await use_case.execute(domain_request)
        logger.info("Successfully generated response")
        return ChatResponseSchema(answer=response.answer)
        
    except EmptyInputException as e:
        logger.warning(f"Empty input exception: {e}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except RateLimitException as e:
        logger.warning(f"Rate limit exception: {e}")
        raise HTTPException(status_code=status.HTTP_429_TOO_MANY_REQUESTS, detail=str(e))
    except APITimeoutException as e:
        logger.error(f"API timeout exception: {e}")
        raise HTTPException(status_code=status.HTTP_504_GATEWAY_TIMEOUT, detail=str(e))
    except LLMServiceException as e:
        logger.error(f"LLM service exception: {e}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected exception: {e}", exc_info=True)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="An unexpected error occurred.")
