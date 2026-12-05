# DemanDish — Predict, Prep, Profit.

Smart campus dining intelligence built for **ACM BMSCE Hackathon — Neural Nexus 2026** (**Track 4 · PS 05**). **DemanDish** helps campus canteens reduce surplus food waste, avoid stockouts, and protect kitchen margins through context-aware meal demand forecasting.

## Why DemanDish?

Campus canteen demand rarely stays flat from day to day. Rainy weather keeps students on campus during lunch, exam weeks reduce footfall, and fests or hackathons create sudden demand spikes. Cooking from an unadjusted rolling average often causes either heavy leftovers or early sell-outs.

**DemanDish** bridges forecasting and day-to-day kitchen execution by combining:

* **Context-driven demand adjustments** for campus headcount scale, day of the week, weather, schedule/event, meal slot, and dish selection.
* **A tunable kitchen safety buffer** (`0%` to `+10%`) to balance zero-waste goals against peak-service cushioning.
* **Actionable kitchen outputs**, including scaled ingredient/portion prep quantities, food waste, $\text{CO}_2\text{e}$, and cost savings estimates, plus per-serving nutrition and batch sufficiency checks.

## Key Features

* **Landing-to-Dashboard Experience (`index.html` -> `dashboard.html`):** Opens into an animated hero landing page with instant launch via the **Launch Forecaster** button or the `Enter` key, plus one-click **Home** navigation back from the dashboard.
* **One-Click Scenario Presets:** Quickly test *Normal Campus Day*, *Rainy Lunch Surge*, *Exam Week Dip*, and *Fest / Campus Event* configurations.
* **Granular Context Controls:** Adjust campus diner scale (`~800`, `~2,000`, or `~2,800`), day of week (`Mon`–`Sat`), weather condition, campus schedule/event, meal slot (`Breakfast`, `Lunch`, `Snacks`, `Dinner`), dish choice, and safety buffer (`0%`–`+10%`).
* **Dynamic Kitchen Prep Sheet & Impact Metrics:** Automatically scales recipe/portion requirements to the recommended prep target and estimates daily food saved, $\text{CO}_2\text{e}$ avoided, and cost saved.
* **Interactive Charts & Theme Support:** Toggle between *7-Day Trend* and *Meal Slots*, switch between *Bar* and *Line* visualizations, isolate series via the chart legend, and toggle between light and dark themes.
* **Meal Nutrition & Sufficiency Snapshot:** Displays calories, protein, carbohydrates, fat, and fiber per serving alongside health and prep-sufficiency indicators.

## Repository Structure

```text
Neural-Nexus-Project/
├── index.html          # Animated landing page ("Predict, prep, profit.")
├── dashboard.html      # Interactive demand forecaster, prep sheet, charts & nutrition card
└── README.md           # Project overview, features, and run instructions
```

## Quick Start

### Option 1: Open Directly in a Browser

1. Clone or download the `RaghviK-08/Neural-Nexus-Project` repository.
2. Double-click `index.html` (or open it in Chrome, Edge, Firefox, or Safari).
3. Click **Launch Forecaster**—or press `Enter`—to open `dashboard.html`.

### Option 2: Run via a Local Static Server or GitHub Pages

* **VS Code Live Server:** Open the project folder in VS Code and launch `index.html` with Live Server.
* **Python HTTP Server:**

  
```bash
  python -m http.server 8000
  
```

  Then visit `http://localhost:8000/index.html` in your browser.
* **GitHub Pages:** Host the repository from the branch and root folder containing `index.html` and `dashboard.html`.

## Demo Walkthrough

1. Start on `index.html` to showcase the problem framing and click **Launch Forecaster**.
2. On `dashboard.html`, select **Normal Campus Day** to establish the baseline, predicted demand, recommended prep, and kitchen prep sheet.
3. Click **Rainy Lunch Surge** or **Fest / Campus Event** (or adjust the **Safety Buffer** slider) to show how predicted plates, ingredient quantities, and waste/cost savings update in real time.
4. Switch the chart between **7-Day Trend** and **Meal Slots** (or **Bar** and **Line**), and inspect the **Meal Nutrition, Health & Sufficiency** card for the selected dish.

## Team & Hackathon Context

* **Team:** Neural Nexus
* **Event:** ACM BMSCE Hackathon — Neural Nexus 2026
* **Track & Problem Statement:** Track 4 · PS 05 (Smart Campus Dining & Food Waste Reduction)# Neural-Nexus-Project
