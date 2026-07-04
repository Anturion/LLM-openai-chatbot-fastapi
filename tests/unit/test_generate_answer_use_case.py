"""Unit tests for GenerateAnswerUseCase."""

from unittest.mock import AsyncMock
import pytest

from src.application.use_cases.generate_answer_use_case import GenerateAnswerUseCase
from src.domain.entities.chat import ChatRequest
from src.domain.exceptions.custom_exceptions import EmptyInputException

# ---------------------------------------------------------------------------
# Scenario: happy path
# ---------------------------------------------------------------------------

class TestShouldGenerateAnswerSuccessfully:
    def given(self) -> None:
        self.llm_service = AsyncMock()
        self.use_case = GenerateAnswerUseCase(self.llm_service)
        self.request = ChatRequest(question="How do I reset my password?")
        self.llm_service.generate_response.return_value = "You can reset it in the settings."

    async def when(self) -> None:
        self.result = await self.use_case.execute(self.request)

    def then(self) -> None:
        self.llm_service.generate_response.assert_called_once_with("How do I reset my password?")
        assert self.result.answer == "You can reset it in the settings."

@pytest.mark.asyncio
async def test_should_generate_answer_successfully() -> None:
    test = TestShouldGenerateAnswerSuccessfully()
    test.given()
    await test.when()
    test.then()

# ---------------------------------------------------------------------------
# Scenario: empty input raises EmptyInputException
# ---------------------------------------------------------------------------

class TestShouldRaiseEmptyInputExceptionWhenQuestionIsEmpty:
    def given(self) -> None:
        self.llm_service = AsyncMock()
        self.use_case = GenerateAnswerUseCase(self.llm_service)
        self.request = ChatRequest(question="   ")

    async def when(self) -> None:
        with pytest.raises(EmptyInputException) as exc_info:
            await self.use_case.execute(self.request)
        self.exc = exc_info.value

    def then(self) -> None:
        self.llm_service.generate_response.assert_not_called()
        assert "cannot be empty" in self.exc.message.lower()

@pytest.mark.asyncio
async def test_should_raise_empty_input_exception_when_question_is_empty() -> None:
    test = TestShouldRaiseEmptyInputExceptionWhenQuestionIsEmpty()
    test.given()
    await test.when()
    test.then()

# ---------------------------------------------------------------------------
# Scenario: unexpected service error raises the same exception
# ---------------------------------------------------------------------------

class TestShouldBubbleUpServiceExceptions:
    def given(self) -> None:
        self.llm_service = AsyncMock()
        self.use_case = GenerateAnswerUseCase(self.llm_service)
        self.request = ChatRequest(question="What is 2+2?")
        self.llm_service.generate_response.side_effect = Exception("Service unavailable")

    async def when(self) -> None:
        with pytest.raises(Exception) as exc_info:
            await self.use_case.execute(self.request)
        self.exc = exc_info.value

    def then(self) -> None:
        assert str(self.exc) == "Service unavailable"

@pytest.mark.asyncio
async def test_should_bubble_up_service_exceptions() -> None:
    test = TestShouldBubbleUpServiceExceptions()
    test.given()
    await test.when()
    test.then()
