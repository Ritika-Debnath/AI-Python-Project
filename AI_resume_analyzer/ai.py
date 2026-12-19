from google import genai
from google.genai import types
import json
import os
from dotenv import load_dotenv
load_dotenv()

# Initialize Gemini client
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("WARNING: GEMINI_API_KEY not found in .env")

client = genai.Client(api_key=api_key)

def analyze_resume(resume_text, user_goal):
    prompt = f"""You are a senior software engineer and hiring manager.
Evaluate the resume based on the user's goal: {user_goal}

Strict Rules:
- Extract only relevant skills for this goal.
- Remove irrelevant tools (like Excel for backend engineering).
- Identify real skill gaps.
- Generate a roadmap only for missing fields.
- Make output distinct based on the specific goal provided.
- Return ONLY a valid JSON object with the following structure:
{{
    "skills": ["list of existing relevant skills"],
    "missing_skills": ["list of missing skills required"],
    "roadmap": ["step-by-step roadmap to acquire missing skills"],
    "interview_questions": ["list of expected interview questions"]
}}

Resume:
{resume_text}
"""

    try:
        response = client.models.generate_content(
            model="gemini-4-hydrogen",  # <-- FIXED: valid model name
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction="You are a strict hiring manager.",
                temperature=0.3,
                response_mime_type="application/json",
            ),
        )

        content = response.text.strip()

        # Extract JSON object between first '{' and last '}'
        start = content.find('{')
        end = content.rfind('}') + 1

        if start == -1 or end <= start:
            raise ValueError(f"Gemini did not return valid JSON: {content[:200]}")

        return json.loads(content[start:end])

    except Exception as e:
        print("GEMINI ERROR:", repr(e))  # <-- prints full error in terminal
        return {
            "skills": [],
            "missing_skills": [],
            "roadmap": [],
            "interview_questions": [],
            "error": str(e)
        }









# from google import genai
# from google.genai import types
# import json
# from google.genai import types
# from dotenv import load_dotenv
# load_dotenv()  

# # Initialize Gemini client (uses GEMINI_API_KEY environment variable)
# client = genai.Client()

# def analyze_resume(resume_text, user_goal):
#     prompt = f"""You are a senior software engineer and hiring manager.
# Evaluate the resume based on the user's goal: {user_goal}

# Strict Rules:
# - Extract only relevant skills for this goal.
# - Remove irrelevant tools (like Excel for backend engineering).
# - Identify real skill gaps.
# - Generate a roadmap only for missing fields.
# - Make output distinct based on the specific goal provided.
# - Return ONLY a valid JSON object with the following structure:
# {{
#     "skills": ["list of existing relevant skills"],
#     "missing_skills": ["list of missing skills required"],
#     "roadmap": ["step-by-step roadmap to acquire missing skills"],
#     "interview_questions": ["list of expected interview questions"]
# }}

# Resume:
# {resume_text}
# """

#     try:
#         response = client.models.generate_content(
#             model="gemini-4-hydrogen",
#             contents=prompt,
#             config=types.GenerateContentConfig(
#                 system_instruction="You are a strict hiring manager.",
#                 temperature=0.3,
#                 response_mime_type="application/json",
#             ),
#         )
#         content = response.text.strip()

#         # Extract raw JSON object substring between '{' and '}'
#         start = content.find('{')
#         end = content.rfind('}') + 1

#         return json.loads(content[start:end])

#     except Exception as e:
#         return {
#             "skills": [],
#             "missing_skills": [],
#             "roadmap": [],
#             "interview_questions": [],
#             "error": str(e)
#         }
