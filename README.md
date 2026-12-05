<div align="center">

# 🍽️ DemanDish
### *✦ Predict, Prep, Profit.*

**AI-Powered Food Waste & Meal Demand Forecaster for Smart Campus Dining**

[![Hackathon](https://img.shields.io/badge/ACM_BMSCE_Hackathon-Track_4_%C2%B7_PS_05-ec4899?style=for-the-badge)](https://github.com)
[![Team](https://img.shields.io/badge/Team-Neural_Nexus-7e22ce?style=for-the-badge)](https://github.com)
[![Domain](https://img.shields.io/badge/Domain-ClimateTech_%26_Sustainability-10b981?style=for-the-badge)](https://github.com)
[![Stack](https://img.shields.io/badge/Built_With-HTML5_%C2%B7_Tailwind_%C2%B7_Chart.js-0ea5e9?style=for-the-badge)](https://github.com)

---

*Eliminate canteen food waste and protect kitchen margins using context-aware meal forecasting—factoring in campus schedules, weather shifts, menu popularity, and live student headcount.*

**[🚀 Launch Live Demo](https://raghvik-08.github.io/Neural-Nexus-Project/)** · **[✨ Key Features](#core-features)** · **[🧠 Forecasting Logic](#how-the-forecasting-engine-works)** · **[📁 Project Structure](#project-structure)**

</div>

---

## 🌍 The Problem

University canteens and campus dining halls rely on **static historical averages** or gut-feel estimates when prepping daily meals. Because campus footfall fluctuates wildly due to **exam weeks, rainy afternoons, lab schedules, and college fests**, kitchens face two costly outcomes:

1. **Over-Preparation (Food Waste & Margin Loss):** Unsold rice, sambar, chapatis, and snacks end up in landfills—wasting money, water, and increasing Scope 3 methane/CO₂e emissions.
2. **Under-Preparation (Stockouts & Long Queues):** Sudden surges (like rainy lunch hours or hackathons) cause popular dishes to run out early, hurting student satisfaction.

---

## 💡 Our Solution: DemanDish

**DemanDish** bridges the gap between raw campus context and actionable kitchen execution. Instead of giving kitchen staff abstract data science charts, DemanDish translates multi-variable campus signals into **exact gram- and liter-level ingredient prep sheets** before cooking begins.

---

## ✨ Core Features

| Feature | What It Does | Kitchen & Campus Impact |
| :--- | :--- | :--- |
| **🎯 Context-Aware Forecast Engine** | Adjusts 7-day rolling baselines across **5 real-time variables**: Campus Scale, Day of Week, Weather, Campus Events, and Dish Choice. | Prevents blind over-cooking during Exam Weeks (`-22%`) and prepares for Fest surges (`+32%`). |
| **🛡️ Interactive Kitchen Safety Buffer** | Real-time `0%` to `+10%` cushion slider with instant visual feedback (`Sufficient`, `Insufficient Prep`, or `Over-Prepared`). | Lets chefs balance zero-waste goals against peak-hour stockout risk. |
| **📋 Automated Kitchen Prep Sheet** | Converts predicted plate counts into exact raw ingredient weights (`kg`, `L`, `pcs`) tailored to the selected dish. | Eliminates mental math for cooks prepping batter, dough, rice, and gravies. |
| **🌱 Daily Sustainability & Cost Tracker** | Calculates **Food Saved (`kg`)**, **CO₂e Avoided (`kg`)**, and **Daily Cost Savings (`₹`)** compared to naive static prep. | Quantifies environmental ROI and protects canteen operating margins. |
| **🥗 Meal Nutrition & Sufficiency Audit** | Evaluates per-serving **Calories, Protein, Carbs, Fat, and Fiber** against daily dietary reference targets. | Helps dining managers balance healthy menus (e.g., *Millet Bowl*, *Moong Chilla*) with student demand. |
| **📊 Interactive Multi-View Analytics** | Switch seamlessly between **7-Day Weekly Trends** vs. **Meal Slots** and **Bar** vs. **Line** charts with Dark/Light mode support. | Compares *Baseline*, *Predicted Demand*, *Observed Actuals*, and *Recommended Prep* at a glance. |

---

## 🧠 How the Forecasting Engine Works

DemanDish computes recommended kitchen portions using a multi-factor demand pipeline:

```text
┌──────────────────────┐     ┌───────────────────────────────────────────┐
│  7-Day Slot Baseline │ ──▶ │           Context Multipliers             │
│ (Breakfast / Lunch / │     │ • Campus Scale (800 / 2,000 / 2,800)      │
│   Snacks / Dinner)   │     │ • Day of Week (Mon–Sat attendance curve)  │
└──────────────────────┘     │ • Weather (Pleasant, Sunny, Rainy, Storm) │
                             │ • Schedule (Regular, Exam, Fest, Hack)    │
                             │ • Dish Popularity Factor                  │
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

## 📁 Project Structure

```text
Neural-Nexus-Project/
├── index.html          # Hero landing page ("Predict, prep, profit.") with Launch Forecaster CTA
├── dashboard.html      # Interactive demand forecaster, kitchen prep sheet, charts & nutrition card
└── README.md           # Project overview, forecasting engine, and setup instructions
```

---

## 🚀 Quick Start & Demo Walkthrough

1. Open `https://raghvik-08.github.io/Neural-Nexus-Project/` (or open `index.html` locally in your browser).
2. Click **Launch Forecaster**—or press `Enter`—to open `dashboard.html`.
3. Select a scenario preset (**Normal Campus Day**, **Rainy Lunch Surge**, **Exam Week Dip**, or **Fest / Campus Event**) and adjust the **Safety Buffer** slider (`0%` to `+10%`).
4. Inspect the updated **Kitchen Prep Sheet**, **Daily Sustainability Impact**, **Meal Nutrition, Health & Sufficiency** card, and **7-Day Trend / Meal Slots** chart.

---

## 👥 Team & Hackathon Context

* **Team:** Neural Nexus
* **Event:** ACM BMSCE Hackathon — Neural Nexus 2026
* **Track & Problem Statement:** Track 4 · PS 05

