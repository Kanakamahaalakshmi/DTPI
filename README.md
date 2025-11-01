# NutriWise — Personalized Diet Recommender (Weekly + Micronutrients)

**New in v2**
- Weekly plan generator (7 days) with day-wise nutrition summaries
- Consolidated shopping list (aggregated grams per item)
- Micronutrient checks: Iron (mg), B12 (µg), Calcium (mg) — simple RDA flags
- Expanded `foods.csv` with Telugu/Tamil/North-Indian & hostel-friendly items

## Run
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
