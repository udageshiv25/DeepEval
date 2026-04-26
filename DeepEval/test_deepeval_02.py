from deepeval.test_case import LLMTestCase
from deepeval import assert_test
from deepeval.metrics import AnswerRelevancyMetric,HallucinationMetric,ExactMatchMetric
from deepeval.models import GPTModel
from dotenv import load_dotenv
import os
import pytest

# Load environment variables from .env
load_dotenv()

# Configure Groq for DeepEval (Groq uses OpenAI-compatible API)
groq_api_key = os.getenv("GROQ_API_KEY")
groq_model = GPTModel(
    model="llama-3.3-70b-versatile",
    api_key=groq_api_key,
    base_url="https://api.groq.com/openai/v1"
)

def test_hello_world_deepeval():
    test = LLMTestCase(
        name="test_hello_world_deepeval",
        input="Hello World",
        expected_output="Hello World",
        actual_output="Hello World",
        context=["Hello World is a common starting program."],
        retrieval_context=["Hello World is a common starting program."]
    )

    metric = [
        AnswerRelevancyMetric(threshold=0.5, model=groq_model),
        HallucinationMetric(threshold=0.5, model=groq_model),
        ExactMatchMetric(threshold=0.5)
    ]

    assert_test(test, metric)