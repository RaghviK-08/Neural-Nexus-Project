<div align="center">

# 🍽️ DemanDish
### *✦ Predict, Prep, Profit.*

**AI-Powered Food Waste & Meal Demand Forecaster for Smart Campus Dining**

[![Hackathon](https://img.shields.io/badge/ACM_BMSCE_Hackathon-Track_4_%C2%B7_PS_05-ec4899?style=for-the-badge)](https://github.com)
![Team](https://img.shields.io/badge/Team-AI_Bandits-7e22ce?style=for-the-badge)
[![Domain](https://img.shields.io/badge/Domain-ClimateTech_%26_Sustainability-10b981?style=for-the-badge)](https://github.com)
[![Stack](https://img.shields.io/badge/Built_With-HTML5_%C2%B7_Tailwind_%C2%B7_FastAPI_%C2%B7_Gemini_2.5_Flash-0ea5e9?style=for-the-badge)](https://github.com)

---

*Eliminate canteen food waste and protect kitchen margins using context-aware meal forecasting—factoring in campus schedules, weather shifts, menu popularity, and live student headcount.*

**[🚀 Launch Live Demo](https://raghvik-08.github.io/Neural-Nexus-Project/)** · **[✨ Core Features](#core-features)** · **[🤖 Gemini AI Backend](#gemini-ai-backend)** · **[🧠 Forecasting Logic](#forecasting-logic)** · **[📁 Project Structure](#project-structure)**

</div>

---

<a id="problem"></a>
## 🌍 The Problem

University canteens and campus dining halls rely on **static historical averages** or gut-feel estimates when prepping daily meals. Because campus footfall fluctuates wildly due to **exam weeks, rainy afternoons, lab schedules, and college fests**, kitchens face two costly outcomes:

1. **Over-Preparation (Food Waste & Margin Loss):** Unsold rice, sambar, chapatis, and snacks end up in landfills—wasting money, water, and increasing Scope 3 methane/CO₂e emissions.
2. **Under-Preparation (Stockouts & Long Queues):** Sudden surges (like rainy lunch hours or hackathons) cause popular dishes to run out early, hurting student satisfaction.

---

<a id="solution"></a>
## 💡 Our Solution: DemanDish

**DemanDish** bridges the gap between raw campus context and actionable kitchen execution. Instead of giving kitchen staff abstract data science charts, DemanDish translates multi-variable campus signals into **exact gram- and liter-level ingredient prep sheets** before cooking begins.

---

<a id="core-features"></a>
## ✨ Core Features

| Feature | What It Does | Kitchen & Campus Impact |
| :--- | :--- | :--- |
| **🎯 Context-Aware Forecast Engine** | Adjusts 7-day rolling baselines across **5 real-time variables**: Campus Scale, Day of Week, Weather, Campus Events, and Dish Choice. | Prevents blind over-cooking during Exam Weeks (`-22%`) and prepares for Fest surges (`+32%`). |
| **🤖 Gemini 2.5 Flash LLM Backend** | FastAPI microservice (`server.py`) that parses structured campus variables + free-text live notices into calibrated predictions and chef briefings. | Adapts instantly to ad-hoc campus announcements (e.g., sudden hackathons or rainstorms) with structured JSON outputs. |
| **🛡️ Interactive Kitchen Safety Buffer** | Real-time `0%` to `+10%` cushion slider with instant visual feedback (`Sufficient`, `Insufficient Prep`, or `Over-Prepared`). | Lets chefs balance zero-waste goals against peak-hour stockout risk. |
| **📋 Automated Kitchen Prep Sheet** | Converts predicted plate counts into exact raw ingredient weights (`kg`, `L`, `pcs`) tailored to the selected dish. | Eliminates mental math for cooks prepping batter, dough, rice, and gravies. |
| **🌱 Daily Sustainability & Cost Tracker** | Calculates **Food Saved (`kg`)**, **CO₂e Avoided (`kg`)**, and **Daily Cost Savings (`₹`)** compared to naive static prep. | Quantifies environmental ROI and protects canteen operating margins. |
| **🥗 Meal Nutrition & Sufficiency Audit** | Evaluates per-serving **Calories, Protein, Carbs, Fat, and Fiber** against daily dietary reference targets. | Helps dining managers balance healthy menus (e.g., *Millet Bowl*, *Moong Chilla*) with student demand. |
| **📊 Interactive Multi-View Analytics** | Switch seamlessly between **7-Day Weekly Trends** vs. **Meal Slots** and **Bar** vs. **Line** charts with Dark/Light mode support. | Compares *Baseline*, *Predicted Demand*, *Observed Actuals*, and *Recommended Prep* at a glance. |

---

<a id="gemini-ai-backend"></a>
## 🤖 Gemini AI Backend (`server.py`)

DemanDish is powered by a **Python FastAPI** backend (`server.py`) integrated with the **Google GenAI SDK (`gemini-2.5-flash`)** to combine quantitative forecasting with natural-language context reasoning:

* **Structured Schema Enforcement:** Uses Pydantic (`ForecastResponse`) with Gemini's `response_schema` (`application/json`, `temperature=0.2`) to guarantee reliable, type-safe outputs (`predicted_plates`, `ai_suggested_buffer_pct`, `context_multiplier_pct`, `chef_briefing`, and `reasoning_tags`).
* **Live Campus Notice Override:** Accepts unstructured campus context notes (e.g., *"ACM Hackathon lunch rush at 1 PM + light drizzle"*) alongside tabular selectors to dynamically adjust demand and generate a 1-sentence **Chef Bear Prep Helper** tip.
* **Resilient Deterministic Fallback:** Includes an automatic rule-based fallback engine (`fallback_forecast`) so the dashboard remains 100% operational offline or when `GEMINI_API_KEY` is not configured.

---

<a id="forecasting-logic"></a>
## 🧠 How the Forecasting Engine Works

DemanDish computes recommended kitchen portions using a hybrid AI + multi-factor demand pipeline:

```text
┌──────────────────────┐     ┌───────────────────────────────────────────┐
│  7-Day Slot Baseline │ ──▶ │      Context Signals & Gemini 2.5 Flash   │
│ (Breakfast / Lunch / │     │ • Campus Diners (800 / 2,000 / 2,800)     │
│   Snacks / Dinner)   │     │ • Day of Week (Mon–Sat attendance curve)  │
└──────────────────────┘     │ • Weather (Pleasant, Sunny, Rainy, Storm) │
                             │ • Schedule (Regular, Exam, Fest, Hack)    │
                             │ • Dish Choice & Live Campus Notice        │
                             └─────────────────────┬─────────────────────┘
                                                   │
                                                   ▼
┌──────────────────────┐     ┌───────────────────────────────────────────┐
│  Kitchen Prep Sheet  │ ◀── │         Recommended Prep Target           │
│ • Rice / Batter (kg) │     │   Predicted Demand × (1 + Safety Buffer)  │
│ • Dal / Gravy (L)    │     └───────────────────────────────────────────┘
│ • Rotis / Snacks(pcs)│
└──────────────────────┘
```

---

<a id="project-structure"></a>
## 📁 Project Structure

```text
Neural-Nexus-Project/
├── index.html          # Hero landing page ("Predict, prep, profit.") with Launch Forecaster CTA
├── dashboard.html      # Interactive demand forecaster, kitchen prep sheet, charts & nutrition card
├── server.py           # FastAPI backend integrating Google Gemini 2.5 Flash (/api/forecast)
├── requirements.txt    # Python backend dependencies (fastapi, uvicorn, google-genai, pydantic)
└── README.md           # Project overview, forecasting engine, and setup instructions
```

---

## ⚙️ Quick Start & Local Setup

1. **Install Backend Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set Your Gemini API Key & Start the Server**
   ```bash
   export GEMINI_API_KEY="your_api_key_here"   # On Windows PowerShell: $env:GEMINI_API_KEY="your_api_key_here"
   uvicorn server:app --reload --port 8000
   ```

3. **Launch the Frontend**
   Open `index.html` in your browser and press **`Enter`** (or click **Launch Forecaster**) to open `dashboard.html`[cite: 6, 7, 8, 9].
