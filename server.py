import os
import traceback
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

app = FastAPI(title="DemanDish LLM Forecasting API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Reads from PowerShell $env:GEMINI_API_KEY, or paste your key inside the second quotes below
HARDCODED_KEY = ""


class ForecastRequest(BaseModel):
    campus_diners: int
    day: str
    weather: str
    event: str
    meal_slot: str
    dish_label: str
    baseline_plates: int
    user_buffer_pct: int
    campus_note: str = ""


class ForecastResponse(BaseModel):
    predicted_plates: int = Field(description="Predicted meal servings needed")
    ai_suggested_buffer_pct: int = Field(ge=0, le=12, description="Recommended safety buffer percentage")
    context_multiplier_pct: float = Field(description="Percentage change vs baseline, e.g., 14.5 or -18.0")
    chef_briefing: str = Field(description="Short 1-sentence actionable tip for kitchen staff")
    reasoning_tags: list[str] = Field(description="2-3 short factors driving the forecast")


def fallback_forecast(req: ForecastRequest) -> ForecastResponse:
    day_mult = {"Mon": 1.03, "Tue": 1.00, "Wed": 1.00, "Thu": 1.05, "Fri": 0.91, "Sat": 0.62}.get(req.day, 1.0)
    weather_mult = {"Pleasant": 1.00, "Sunny": 0.95, "Rainy": 1.14, "Monsoon": 0.86}.get(req.weather, 1.0)
    event_mult = {"Regular": 1.00, "Exam": 0.78, "Fest": 1.32, "Hackathon": 1.18}.get(req.event, 1.0)
    note_boost = 1.08 if any(w in req.campus_note.lower() for w in ["surge", "hackathon", "fest", "crowd", "rain", "rush"]) else 1.0

    mult = day_mult * weather_mult * event_mult * note_boost
    predicted = max(20, round(req.baseline_plates * mult))
    delta_pct = round((mult - 1.0) * 100, 1)
    suggested_buf = 6 if req.event in ("Fest", "Hackathon") or req.weather == "Rainy" else (2 if req.event == "Exam" else 3)

    return ForecastResponse(
        predicted_plates=predicted,
        ai_suggested_buffer_pct=suggested_buf,
        context_multiplier_pct=delta_pct,
        chef_briefing=f"Scaled {req.dish_label} for {req.weather.lower()} {req.day} ({req.event}) to minimize leftovers.",
        reasoning_tags=[req.day, req.weather, req.event],
    )


@app.post("/api/forecast", response_model=ForecastResponse)
def generate_forecast(req: ForecastRequest):
    api_key = (HARDCODED_KEY or os.environ.get("GEMINI_API_KEY", "")).strip()
    if not api_key or api_key.startswith("YOUR_"):
        print("[DemanDish] No valid GEMINI_API_KEY found — returning fallback forecast.")
        return fallback_forecast(req)

    try:
        client = genai.Client(api_key=api_key)
        prompt = f"""
        You are the AI demand forecasting engine for DemanDish, a smart campus dining planner at BMSCE.
        Predict meal demand and kitchen prep adjustments using these parameters:
        - Campus Diners: {req.campus_diners}
        - Day of Week: {req.day}
        - Weather: {req.weather}
        - Campus Schedule / Event: {req.event}
        - Meal Slot: {req.meal_slot}
        - Dish Selected: {req.dish_label}
        - 7-Day Rolling Baseline: {req.baseline_plates} plates
        - Kitchen Staff Current Safety Buffer: {req.user_buffer_pct}%
        - Live Campus Notice / Context Note: "{req.campus_note or 'None'}"
        """

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=ForecastResponse,
                temperature=0.2,
            ),
        )
        return ForecastResponse.model_validate_json(response.text)
    except Exception as e:
        print("[DemanDish] Gemini error:", e)
        traceback.print_exc()
        return fallback_forecast(req)