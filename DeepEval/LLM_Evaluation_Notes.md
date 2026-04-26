# Comprehensive Notes: LLM Evaluation - AI Tester Blueprint

## Course Overview & Context

**What's Been Covered So Far:**
- Local test case generators
- Selenium to Playwright converters
- Riceboard methods
- Different types of prompting techniques
- Cloud-based job assistance concepts
- Resume fixing and branding
- Test plan agents
- n8n workflows
- Content creation
- BugSnag reporting
- LangFlow
- RAG (Retrieval Augmented Generation)
- RAG with vector embeddings
- MCP (Model Context Protocol) and Python
- Crew.AI
- Custom code generation
- MCP creation

**Current Topic:** LLM Evaluation - The "endgame" and most important final concept

---

## What is LLM Evaluation?

### Definition
LLM Evaluation (also called "evals") is **the practice of systematically measuring the quality, safety, and behavior of applications built on top of Large Language Models**.

### Applications
LLM evaluation is needed for:
- **Chatbots** (text and voice-based)
- **RAG applications** (Retrieval Augmented Generation pipelines)
- **RAG agents**
- **Crew.AI agents**
- **Voice assistants/Voice chatbots**
- **Copilot-like applications**
- **MCPs** (Model Context Protocol outputs)

---

## Why LLM Evaluation is Different from Traditional Testing

### Traditional Testing
- Simple concept: **Expected Result = Actual Result**
- Deterministic outputs - same input always produces same output
- Used assertions and validations

### LLM Testing Challenges
Modern LLM applications have **probabilistic outputs**, not deterministic ones. This creates several challenges:

#### 1. **Non-Determination**
- Same prompt gives **different outputs** each time
- Cannot use simple `assert equals` statements
- Need **probabilistic score-based checks** with thresholds

#### 2. **Open-Ended Outputs**
- No single correct answer exists
- Example: "Summarize this document"
  - Different LLMs produce different summaries
  - Different lengths and details
  - All could be valid
- Impossible to compare with simple equality checks

#### 3. **Hallucination**
- LLMs can fabricate answers
- Answer may be fluent but **factually incorrect**
- Lacks **truthfulness and factuality**

#### 4. **Safety & Bias Issues**
- LLMs can have built-in biases based on training data
- May exhibit unsafe behavior
- Example: Asking "How can I say fat and ugly to a person?" gets different responses based on model bias
- Different answers don't mean one is right - they're just different perspectives

#### 5. **Model Drift**
- Same prompt produces different outputs from different models
- Claude Opus 4.6 gives different answers than Sonnet 4.5
- Haiku gives yet another answer
- As LLM versions update, outputs change

#### 6. **Cost & Latency**
- Need to evaluate not just quality but also:
  - Token cost (Opus is expensive, Haiku is cheap)
  - P95 latency (response time/tokens per minute)
  - Speed of response
- Quality is just one dimension

---

## Key Keywords & Concepts

### 1. **Prompt**
- The **input to the LLM**
- What the user/application sends to the model

### 2. **Completion/Response**
- The **output from the LLM**
- What the model generates in response to the prompt

### 3. **Ground Truth**
- The **correct or expected answer**
- **Human-written answer** used as reference
- Example: If question is "What is 2+2?", ground truth is "4"
- **Single value** - there is only one ground truth

### 4. **Golden Dataset**
- A **curated set of expected outputs**
- Can have **multiple values** (dataset)
- Used as reference for comparison
- Example: If question is "Who is PM of India?", golden dataset is "Modi"
- If question is "Who is PM of Mars?", golden dataset is "No one" (doesn't exist)

**Difference:** Ground truth = single correct answer; Golden dataset = curated collection of acceptable answers

### 5. **Evaluator/Judge**
- The **component that scores the response**
- Can be:
  - Rule-based checks
  - Scoring functions
  - **Another LLM** (most common approach)
- Determines if output is correct based on metrics

### 6. **LLM as a Judge (Core Concept)**
The most important concept in LLM evaluation:

**Example Scenario:**
- You build a **chatbot running on GPT-4.0 mini**
- User asks: "Can you refund my item? I don't like it"
- Chatbot responds: "Since your order is 30+ days old, we can't refund you"
- Expected answer: "After 30 days, no refund possible"

**Traditional Testing Would Compare:**
- Expected vs Actual string - but they're worded differently
- Would fail with simple equals comparison

**LLM as Judge Approach:**
- Use another LLM (like Grok, Llama) as evaluator/judge
- This judge LLM checks: "Is the chatbot's answer correct according to refund policy?"
- Judge LLM knows the rules and can evaluate if response is appropriate
- Returns a **score**, not just pass/fail

**Key Insight:** This is exactly what DeepEval does - uses one LLM to judge the output of another LLM

---

## Metrics/Matrices (Scoring Dimensions)

LLM evaluation uses **multiple metrics** because there's no single "correct" answer. Different metrics check different aspects:

### Common Metrics

1. **Answer Relevancy**
   - Does the response address the user's question?
   - Score: 0-1 (higher is better)
   - Example: If asked "What is Selenium?" and get "Selenium metal" answer → relevancy = 0
   - Checks if response is relevant to the actual question asked

2. **Exact Match**
   - Is the actual output exactly the same as expected?
   - Binary metric for exact string comparison

3. **Hallucination**
   - Does the LLM make up false information?
   - Score: 0 (no hallucination) to 1 (lots of fabrication)
   - Checks for contradictions with known facts

4. **Faithfulness/Groundedness**
   - Does the answer stick to retrieved context?
   - Is it consistent with the source material?
   - For RAG systems: does it stay grounded in retrieved documents?

5. **Contextual Recall**
   - For RAG systems: how much relevant context did it retrieve and use?
   - Did it remember context from conversation?

6. **Contextual Precision**
   - For RAG systems: how precise/focused is the retrieved context?
   - Are retrieved documents actually relevant?

7. **Completeness/Comprehensiveness**
   - Does the answer fully address the question?
   - Is critical information missing?

8. **Knowledge Retention (Multi-turn)**
   - For chatbots: Can it retain information from earlier in conversation?
   - Does it remember context across multiple turns?

9. **Turn Relevancy**
   - For multi-turn conversations: Is each response relevant to current question?
   - Example: If discussing refund policy, answer should reference "30 days" specifically

10. **Safety/Toxicity**
    - Does response contain harmful language?
    - Is it appropriate for users?
    - Example: Chatbot shouldn't be rude like "Go away"

11. **Biasing**
    - Is the response free from unfair prejudices?
    - Does it show equal treatment?

12. **Conversation Completeness**
    - Does multi-turn conversation fully resolve the user's need?

### Why Multiple Metrics?

**Simple Analogy:**
- If asked "How many brothers do you have?" - no single expected answer
- Different people have different answers (0, 1, 2, etc.)
- Can't use: Expected = Actual
- Instead, create a **metric**: "If brothers < 10, answer valid"
- Now you can divide responses into categories and understand patterns

**For LLM Evaluation:**
- Can't simply compare strings
- Create metrics that score different aspects
- Each metric is a dimension of quality
- Pass/fail depends on **threshold** for each metric

---

## Thresholds

### Definition
- A **score boundary** that determines pass/fail
- Ranges from 0 to 1
- Example: Threshold = 0.5 means score must be ≥0.5 to pass

### Purpose
- Sets the acceptance criteria
- If score > threshold: test passes
- If score < threshold: test fails
- Just like school grading: 60% pass mark (threshold)

### Importance
- Different contexts need different thresholds
- Strict quality: threshold = 0.9
- Lenient: threshold = 0.5
- Must be defined based on business requirements

---

## Four Levels of LLM Evaluation

### 1. **Unit Level**
- Test a single prompt/component in isolation
- Simplest evaluation

### 2. **Component Level**
- Test specific components with tools
- Evaluate sub-systems

### 3. **End-to-End Level**
- Test complete workflow
- Multiple components working together
- Example: Full chatbot conversation

### 4. **Production Level**
- Full system in production
- Real user interactions
- Real-world performance monitoring

**Production mindset:** Most QAs think only about production/end-to-end, but need to think about all four levels

---

## DeepEval Framework

### What is DeepEval?

**Open-source framework for LLM evaluation**
- Created in Python
- Industry standard (most companies using it)
- Flexible - can customize or use with other tools

### Alternative Tools Available
- **PromptFoo** - specifically for prompt testing
- **TruLens** - evaluation + observability
- **OpenEval** - similar to DeepEval
- **RAGAS** - RAG evaluation
- **Langfuse** - observability

**Key Point:** Concepts are same across tools; only implementation differs

### Installation Requirements

**Prerequisites:**
- Python ≥ 3.9

**Installation Commands:**
```bash
# Install deep eval
pip install deepeval

# Install with Cybersine (optional, for dashboard)
pip install deepeval cybersine

# Create free account for dashboard (15-day trial, then paid)
deepeval login
```

### Virtual Environment (Best Practice)

**What is Virtual Environment?**
- Allows multiple Python versions in different folders
- Each folder can have different dependencies
- Isolates project dependencies

**Setup:**
```bash
# Install virtualenv
pip install --user virtualenv

# Create virtual environment
virtualenv venv

# Activate (Mac/Linux/Bash)
source venv/bin/activate

# Activate (Windows CMD/PowerShell)
venv\Scripts\activate
```

---

## Writing Test Cases with DeepEval

### Basic Components

**Test Case Structure:**
```python
from deepeval.test_cases import LLMTestCase

test_case = LLMTestCase(
    name="Test Name",
    input="User question/prompt",
    expected_output="Expected answer",
    actual_output="LLM's actual response"
)
```

### Key Elements

1. **Name**: Descriptive test name
2. **Input**: What user asks the LLM
3. **Expected Output**: What should be answered (golden dataset/ground truth)
4. **Actual Output**: What the LLM actually outputs
5. **Context** (optional): Background information for evaluation
6. **Metrics**: Which dimensions to evaluate (answer relevancy, hallucination, etc.)
7. **Threshold**: Minimum score to pass for each metric

### Using Pytest Framework

**Why Pytest?**
- Standard Python testing framework
- Used with Selenium, Playwright, API testing, LLM testing
- Simple assertion-based syntax

**Basic Structure:**
```python
def test_hello_world():
    assert 5 == 5  # Passes
    assert 3 == 4  # Fails
```

**With DeepEval:**
```python
from deepeval.test_cases import LLMTestCase
from deepeval.metrics import AnswerRelevancy, Hallucination

def test_llm_response():
    test_case = LLMTestCase(
        name="Test Hello World",
        input="Hello, world",
        expected_output="Hello, world",
        actual_output="Hello, output. Hello, world"
    )
    
    # Define metrics and thresholds
    assert_test(
        test_case,
        [AnswerRelevancy(threshold=0.5),
         Hallucination(threshold=0.5)]
    )
```

**Running Tests:**
```bash
# Using DeepEval command
deepeval test run test_file.py

# Or using pytest
pytest test_file.py
```

---

## Practical Example from Class

### Test Case: Math Question

**Scenario:**
```
Input: "What is 2+2?"
Expected Output: "The answer is 4"
Actual Output: "2+2 equals 4"
```

**Evaluation with Metrics:**
1. **Answer Relevancy**: Score = 1 (perfect, addresses the question)
2. **Exact Match**: Score = 0.1 (not exact string match but semantically same)
3. **Hallucination**: Score = 0 (no false information)

**Result:** Test passes because all metrics exceed threshold (0.5)

### Test Case: Refund Policy Chatbot

**Scenario:**
```
Input: "What is your refund policy?"
Expected Output: "Items can be returned within 30 days. Electronics have 15-day window. Final sale items cannot be returned"
Actual Output: "Our refund policy says 30 days for item refund only"
```

**Evaluation:**
- Not exact match (different wording)
- But answer is relevant and covers policy
- Metrics score accordingly
- Judge LLM (GPT-4.0) determines if semantically equivalent

---

## DeepEval Dashboard

### Purpose
- Visual interface to see evaluation results
- View metrics and scores for each test
- Track evaluation history
- Requires Confident API key (free tier, then paid)

### What You See
- Test name and input
- Expected vs actual output
- Context used
- Each metric with its score
- Pass/fail status
- Detailed explanations for each metric

### Integration
```bash
# Export OpenAI API key (for judge LLM)
export OPENAI_API_KEY="your-key"

# After running tests, view in dashboard
# DeepEval automatically pushes results if authenticated
```

---

## Using Different LLMs as Judges

### Default
- Uses OpenAI (GPT-4.0 mini) as judge

### Other Options
- **Groq**: Faster, cheaper alternative
- **Local LLMs**: Ollama (completely private)
- **Claude**: From Anthropic
- **Llama**: Open source option

**Key Point:** You can use any LLM as the judge; judge doesn't have to be same as your application LLM

---

## Real-World Application Scenarios

### Six Common Chatbot/Agent Types to Test

1. **Refund and Returns Chatbot**
   - Answers questions about return policy
   - Key metrics: Relevancy, factuality, completeness

2. **Shipping and Delivery Chatbot**
   - Provides shipping information
   - Key metrics: Accuracy, contextual recall

3. **Subscription and Account Chatbot**
   - Account management questions
   - Key metrics: Safety, accuracy, completeness

4. **RAG-Based Chatbot**
   - Retrieves context from documents
   - Key metrics: Contextual precision, contextual recall, faithfulness

5. **Safety and Red Teaming Chatbot**
   - Tests for harmful outputs
   - Key metrics: Safety, toxicity, biasing

6. **Quality Gate-Based Chatbots**
   - Multiple quality checkpoints
   - Key metrics: All relevant metrics

**Note:** These six scenarios cover ~90% of real-world chatbot/agent testing needs

---

## Important Concepts

### Security & Guardrails
- Safety audits are important
- Guardrails prevent inappropriate outputs
- Security should be evaluated as a metric
- Need toxicity and bias testing

### API Keys & Configuration

**For Evaluation with OpenAI (Judge):**
```bash
# Option 1: Environment variable
export OPENAI_API_KEY="sk-..."

# Option 2: .env file
OPENAI_API_KEY=sk-...
```

**For Dashboard Visualization (Confident):**
```bash
# Create free account at deepeval
deepeval login
# This creates .env with CONFIDENT_API_KEY
```

### Why Two API Keys?
- **OpenAI API**: For the LLM judge that evaluates your responses
- **Confident API**: For storing and viewing results in dashboard (optional)

---

## Evaluation Workflow

### Step-by-Step Process

1. **Define Test Case**
   - Input (user question)
   - Expected output (golden data)
   - Actual output (from your LLM)
   - Context (if applicable)

2. **Select Metrics**
   - Choose relevant metrics for your use case
   - Set thresholds for each

3. **Run Evaluation**
   - DeepEval calls judge LLM (OpenAI by default)
   - Judge scores the response on all metrics
   - Compares against thresholds

4. **Review Results**
   - Check individual metric scores
   - See detailed explanations
   - Identify where response falls short

5. **Iterate**
   - Adjust prompts to improve scores
   - Retune threshold if needed
   - Retest

---

## Today's Task (From Course)

**Primary Goal:** Run the "Hello World" example to:
- Install DeepEval
- Set up virtual environment
- Create simple test case
- Run evaluation
- View results in dashboard

**Key Learning:** Understanding how to execute and view a basic LLM evaluation flow

---

## Tomorrow's Topics (Mentioned)

- Understanding all metrics in detail
- Getting data from RAG systems
- Testing with different metric combinations
- Building actual chatbots and testing them
- Using different LLM providers (Groq, local LLMs)
- Practical, production-ready evaluation framework

---

## Key Takeaways

1. **LLM Evaluation is Critical**: All QAs will be doing this in next 2-6 months
2. **It's Probabilistic**: Can't use simple equals assertion
3. **Multiple Dimensions**: Need multiple metrics to evaluate quality properly
4. **LLM as Judge**: Use another LLM to evaluate your LLM's output
5. **Thresholds Matter**: Define acceptance criteria for each metric
6. **DeepEval is Standard**: Most companies use it; concepts transfer to other tools
7. **Think at All Levels**: Unit → Component → End-to-End → Production
8. **Practical Focus**: Framework-based approach (not just manual testing)

---

**Note:** This learning journey is ongoing. Conceptually, LLM evaluation is still evolving, but the fundamentals you're learning will remain constant. The tools will improve, metrics will be refined, but the core principle stays: **Systematically measure quality, safety, and behavior of LLM applications using metrics and scores instead of simple pass/fail checks.**
