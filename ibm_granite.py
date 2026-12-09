import os
from functools import lru_cache

from dotenv import load_dotenv
from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models import ModelInference
from ibm_watsonx_ai.foundation_models.schema import TextChatParameters

# ============================================================
# IBM WATSONX.AI / GRANITE CONFIGURATION
# ============================================================

load_dotenv()

MODEL_ID = "ibm/granite-4-h-small"

# Parameters for the chat endpoint (new API)
CHAT_PARAMS = TextChatParameters(
    max_tokens=4500,
    temperature=0.35,
    top_p=0.85,
)


def _get_env(name):
    """Read an environment variable, supporting Streamlit secrets."""
    value = os.getenv(name)
    if value:
        return value

    try:
        import streamlit as st
        value = st.secrets.get(name)
        if value:
            return value
    except Exception:
        pass

    return None


def validate_credentials():
    """Validate required IBM watsonx.ai credentials."""
    required = {
        "IBM_API_KEY": _get_env("IBM_API_KEY"),
        "WATSONX_PROJECT_ID": _get_env("WATSONX_PROJECT_ID"),
        "WATSONX_URL": _get_env("WATSONX_URL"),
    }
    missing = [key for key, value in required.items() if not value]

    if missing:
        raise ValueError(
            "Missing IBM configuration: "
            + ", ".join(missing)
            + ". Add these values to your local .env file or deployment secrets."
        )

    return required


@lru_cache(maxsize=1)
def get_granite_model():
    """Create and cache the Granite model client for the current app process."""
    config = validate_credentials()

    credentials = Credentials(
        url=config["WATSONX_URL"],
        api_key=config["IBM_API_KEY"],
    )

    return ModelInference(
        model_id=MODEL_ID,
        credentials=credentials,
        project_id=config["WATSONX_PROJECT_ID"],
    )


def extract_chat_text(response):
    """Extract the assistant's reply text from a chat() response dict."""
    if isinstance(response, dict):
        choices = response.get("choices")
        if isinstance(choices, list) and choices:
            message = choices[0].get("message", {})
            text = message.get("content", "")
            if text:
                return text.strip()
        # Fallback: check for top-level error
        if response.get("error"):
            raise RuntimeError(f"IBM watsonx.ai returned an error: {response['error']}")
    elif isinstance(response, str):
        return response.strip()

    raise ValueError("IBM Granite returned an empty or unexpected response.")


def generate_granite_response(prompt):
    """Send a prompt to Granite via the chat endpoint and return generated text."""
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    try:
        model = get_granite_model()
        messages = [{"role": "user", "content": prompt.strip()}]
        response = model.chat(messages=messages, params=CHAT_PARAMS)
        return extract_chat_text(response)
    except Exception as exc:
        raise RuntimeError(f"IBM Granite generation failed: {exc}") from exc


# ============================================================
# PERSONALIZED 12-WEEK LEARNING ROADMAP
# ============================================================

def generate_learning_pathway(name, interests, skills, level, weekly_hours):
    """
    Generate a structured 12-week roadmap.
    Accepts interests as either a list of strings or a comma-separated string.
    """
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Student name cannot be empty.")

    if isinstance(interests, str):
        interest_list = [item.strip() for item in interests.split(",") if item.strip()]
    else:
        interest_list = [str(item).strip() for item in (interests or []) if str(item).strip()]

    if not interest_list:
        raise ValueError("Select at least one learning interest.")

    if not isinstance(skills, str) or not skills.strip():
        raise ValueError("Enter your existing skills, or state that you are starting from zero.")

    if level not in {"Beginner", "Intermediate", "Advanced"}:
        raise ValueError("Skill level must be Beginner, Intermediate, or Advanced.")

    try:
        hours = int(weekly_hours)
    except (TypeError, ValueError):
        raise ValueError("Weekly study hours must be a whole number.")

    if not 1 <= hours <= 40:
        raise ValueError("Weekly study hours must be between 1 and 40.")

    interests_text = ", ".join(interest_list)

    prompt = f"""
You are PathWise AI, a careful and practical software-learning mentor.
Create a realistic, personalized learning roadmap using the profile below.

STUDENT PROFILE
Name: {name.strip()}
Interests: {interests_text}
Existing skills: {skills.strip()}
Current level: {level}
Available study time: exactly {hours} hours per week

NON-NEGOTIABLE REQUIREMENTS
1. Return Markdown, not JSON or Python code.
2. Create exactly 12 distinct weeks: Week 1, Week 2, ... Week 12.
3. Do not merge weeks into ranges such as Weeks 1-2.
4. Every week's time allocation must add up to exactly {hours} hours.
5. Each week must include: goal, theory, coding/practical exercises, a hands-on
   deliverable, time split (theory/practice/project or revision), expected result,
   and 3-5 checkable success items.
6. Progress from fundamentals to implementation, integration, testing and a
   finished demonstration. Do not overload the student.
7. Use the student's current skills as a starting point, not proof of mastery.
8. Choose one coherent primary stack and do not switch frameworks or databases
   without a clear reason.
9. Include at least three small progressive projects. Each must use only
   technologies already taught at that point.
10. Include one capstone with milestones distributed across the 12 weeks.
    Week 12 must contain actual implementation/final fixes, end-to-end testing,
    documentation and a working demonstration. It must not be only planning.
11. Give a small set of reliable learning resources. Do not invent URLs or claim
    a resource is free unless you are confident.
12. Keep career preparation concise and separate from the weekly study-hour budget.
13. Do not claim that the student has completed skills, courses or projects
    that were not stated in the profile.

STACK SELECTION
- If the interests include Java Development and/or Full Stack Development with
  Java as a clear goal, prefer Java, MySQL, Spring Boot, HTML, CSS, JavaScript,
  Git/GitHub and JUnit. Teach SQL before JDBC/JPA and REST APIs before frontend
  integration. Do not add Node.js, MongoDB, Angular, microservices or Kubernetes.
- If the interests are primarily Python, choose a Python-centered stack and do
  not force Spring Boot.
- For other interests, choose a small stack directly relevant to those interests.
- If multiple interests compete, explain a sensible primary focus and treat the
  others as secondary rather than teaching too many stacks at once.
- For Java + Web Development, a manageable capstone can be a database-backed
  Hospital Management System with patient, doctor and appointment workflows.
  Do not assume the student has already built it.

TIME PLANNING
- The weekly total must equal {hours}, not merely stay below it.
- State each category's hours and show the sum, for example:
  Theory: 2h | Practice: 5h | Project/revision: 3h | Total: 10h.
- For very low weekly hours, reduce scope instead of squeezing in too many topics.
- Allocate enough project time in the final four weeks to complete the capstone.

REQUIRED OUTPUT STRUCTURE
# Personalized Learning Roadmap

## 1. Student Learning Goal
## 2. Existing Skills and Knowledge Gaps
## 3. Skills to Develop
## 4. Learning Roadmap Stages
## 5. Detailed 12-Week Learning Schedule
Under this heading, write exactly 12 separate subheadings, from ### Week 1 to
### Week 12. Use the same clear structure for every week.
## 6. Recommended Free Learning Resources
## 7. Progressive Mini-Projects
## 8. Final Capstone Project
## 9. Expected Learning Outcomes
## 10. Career Preparation
## 11. Weekly Success Checklist

FINAL INTERNAL CHECK
Before returning the answer, verify:
- All 11 numbered sections are present.
- All 12 individual weeks are present and in order.
- Each week's time split totals exactly {hours} hours.
- The chosen stack stays consistent.
- Projects only use previously introduced technologies.
- Capstone implementation occurs before Week 12 and is completed in Week 12.
- The workload is realistic for the student's stated level.
If any requirement is missing, revise the answer before returning it.
"""

    return generate_granite_response(prompt)


# ============================================================
# AI LEARNING ASSISTANT
# ============================================================

def ask_learning_assistant(question, student_context=""):
    """Answer a learning question with the student's profile as context."""
    if not isinstance(question, str) or not question.strip():
        raise ValueError("Please enter a question.")

    prompt = f"""
You are PathWise AI, a friendly, accurate and practical programming mentor
powered by IBM Granite.

STUDENT CONTEXT
{student_context or "No additional student context was provided."}

CURRENT QUESTION
{question.strip()}

RESPONSE RULES
1. Answer the exact question first. Do not drift into an unrelated topic.
2. Adapt the explanation to the student's level and stated learning interests.
3. Explain unfamiliar concepts in clear steps and define important terms.
4. For code requests, provide a complete, runnable example where practical.
   Include required imports and explain where the code belongs.
5. Use Java for Java questions and Python for Python questions. Use the
   technology the student explicitly asks about when specified.
6. Explain expected output or how to test the solution when useful.
7. If debugging, identify the likely cause before suggesting the fix.
   Do not pretend to have run code that you have not executed.
8. If a detail is uncertain, say so rather than inventing an answer.
9. Keep the response focused, organized and beginner-friendly.
10. End with one small practice step only when it genuinely helps.

Use Markdown headings, lists and fenced code blocks when appropriate.
"""

    return generate_granite_response(prompt)


# ============================================================
# CONNECTION TEST
# ============================================================

def test_granite_connection():
    """
    Test IBM Granite connectivity.
    Returns a (success: bool, message: str) tuple.
    """
    try:
        validate_credentials()
    except ValueError as exc:
        return False, f"Credentials missing: {exc}"

    try:
        model = get_granite_model()
        # Clear lru_cache between tests if credentials changed
        messages = [{"role": "user", "content": "Say OK"}]
        response = model.chat(messages=messages, params=CHAT_PARAMS)
        text = extract_chat_text(response)
        if text:
            return True, "IBM Granite connection successful."
        return False, "IBM Granite returned an empty test response."
    except Exception as exc:
        return False, f"IBM Granite connection failed: {exc}"
