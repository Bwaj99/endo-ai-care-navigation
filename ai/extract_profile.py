import json
from typing import Optional, List

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, ValidationError

load_dotenv()
client = OpenAI()

# ----------------- Pydantic Models -----------------

class Symptoms(BaseModel):
    pelvic_pain_score: Optional[int] = None
    cyclical_pain: Optional[bool] = None
    pain_with_sex: Optional[bool] = None
    bowel_pain: Optional[bool] = None
    urinary_pain: Optional[bool] = None
    heavy_bleeding: Optional[bool] = None
    fatigue: Optional[bool] = None

class FunctionalImpact(BaseModel):
    missed_days_per_month: Optional[int] = None
    er_visits_last_year: Optional[int] = None

class History(BaseModel):
    suspected_endometriosis: Optional[bool] = None
    prior_surgery: Optional[bool] = None
    imaging_done: Optional[bool] = None
    medications_tried: List[str] = []

class Goals(BaseModel):
    pain_relief: Optional[bool] = None
    fertility: Optional[bool] = None
    surgery_information: Optional[bool] = None
    insurance_navigation: Optional[bool] = None

class RedFlags(BaseModel):
    fever: Optional[bool] = None
    fainting: Optional[bool] = None
    severe_acute_pain: Optional[bool] = None
    pregnant: Optional[bool] = None

class Location(BaseModel):
    zip: Optional[str] = None
    state: Optional[str] = None

class PatientProfile(BaseModel):
    symptoms: Symptoms
    functional_impact: FunctionalImpact
    history: History
    goals: Goals
    red_flags: RedFlags
    location: Location

# ----------------- Load Inputs -----------------

with open("data/chats/sample_chat_1.json", encoding="utf-8") as f:
    chat = json.load(f)

with open("data/profiles/profile_schema.json", encoding="utf-8") as f:
    schema = json.load(f)

# ----------------- Build Prompt -----------------

system_msg = (
    "You are a clinical intake assistant. "
    "Extract patient information into the provided JSON schema. "
    "If a value is unknown, use null. "
    "Return ONLY valid JSON. "
    "Do NOT diagnose or speculate."
)

messages = [{"role": "system", "content": system_msg}]
messages.extend(chat)
messages.append({
    "role": "user",
    "content": "Fill this schema exactly. Return only JSON.\n\n" + json.dumps(schema, indent=2)
})

# ----------------- Call LLM -----------------

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages,
    temperature=0
)

raw = response.choices[0].message.content

# ----------------- Parse + Validate -----------------

try:
    profile_dict = json.loads(raw)
except json.JSONDecodeError:
    print("\n❌ Model did not return valid JSON. Raw output below:\n")
    print(raw)
    raise

try:
    profile = PatientProfile(**profile_dict)
except ValidationError as e:
    print("\n❌ JSON didn't match schema. Validation error:\n")
    print(e)
    print("\nRaw JSON:\n")
    print(json.dumps(profile_dict, indent=2))
    raise

print("\n✅ EXTRACTED PATIENT PROFILE:\n")
print(profile.model_dump_json(indent=2))
