import pandas as pd
import streamlit as st
from nutrition import load_config, load_foods, filter_foods, plan_day, plan_week, shopping_list

st.set_page_config(page_title="NutriWise — Personalized Diet Recommender", page_icon="🥗", layout="wide")
st.title("🥗 NutriWise — Personalized Diet Recommender (Weekly + Micronutrients)")
st.caption("Daily or weekly meal plans • Consolidated shopping list • Iron/B12/Calcium checks • Regional foods")

cfg = load_config("config.yaml")
foods = load_foods("foods.csv")

with st.sidebar:
    st.header("User Profile")
    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("Age", min_value=12, max_value=100, value=22)
        height = st.number_input("Height (cm)", min_value=120, max_value=220, value=168)
        activity = st.selectbox("Activity", list(cfg["activity_factors"].keys()), index=1)
    with col2:
        sex = st.selectbox("Sex", ["female","male"], index=0)
        weight = st.number_input("Weight (kg)", min_value=35, max_value=200, value=58)
        goal = st.selectbox("Goal", list(cfg["goals"].keys()), index=1)

    st.header("Preferences")
    diet = st.selectbox("Diet", ["veg","vegan","eggetarian","nonveg"], index=0)
    cuisine = st.selectbox("Cuisine", ["any","indian","south_indian","north_indian","asian","western","global"], index=0)
    allergies = st.multiselect("Allergies", ["dairy","soy","peanut","tree_nut","gluten","eggs"], default=[])

    st.header("Planner")
    weekly = st.checkbox("Generate Weekly Plan (7 days)", value=True)

filtered = filter_foods(foods, diet, set(allergies), cuisine if cuisine!="any" else None)
st.write(f"**Food pool after filters:** {len(filtered)} items")

if st.button("Generate Plan"):
    profile = {"sex": sex, "age": age, "height_cm": height, "weight_kg": weight, "activity": activity, "goal": goal}

    if weekly:
        week_plan, week_summary = plan_week(profile, cfg, filtered)
        st.subheader("Weekly Plan (7 days)")
        st.dataframe(week_plan, use_container_width=True, height=320)

        st.subheader("Weekly Nutrition Summary")
        st.dataframe(week_summary[["day","kcal","protein_g","carb_g","fat_g","iron_mg","b12_mcg","calcium_mg","iron_ok","b12_ok","calcium_ok"]], use_container_width=True)

        # Micronutrient alerts
        low_days = {
            "iron": week_summary[~week_summary["iron_ok"]]["day"].tolist(),
            "b12": week_summary[~week_summary["b12_ok"]]["day"].tolist(),
            "calcium": week_summary[~week_summary["calcium_ok"]]["day"].tolist(),
        }
        if any(len(v)>0 for v in low_days.values()):
            st.warning(f"Micronutrient gaps – Iron (days {low_days['iron']}), B12 (days {low_days['b12']}), Calcium (days {low_days['calcium']}). Consider adding leafy greens, curd/paneer, eggs or fortified foods on those days.")

        # Shopping list
        st.subheader("Consolidated Shopping List")
        shop = shopping_list(week_plan)
        st.dataframe(shop, use_container_width=True)
        st.download_button("Download Week Plan (CSV)", week_plan.to_csv(index=False).encode("utf-8"), "week_plan.csv", "text/csv")
        st.download_button("Download Weekly Summary (CSV)", week_summary.to_csv(index=False).encode("utf-8"), "week_summary.csv", "text/csv")
        st.download_button("Download Shopping List (CSV)", shop.to_csv(index=False).encode("utf-8"), "shopping_list.csv", "text/csv")

    else:
        plan, summary = plan_day(profile, cfg, filtered)
        if plan.empty:
            st.error("No suitable foods matched your filters. Try relaxing cuisine/allergy constraints.")
        else:
            st.subheader("Daily Plan")
            st.dataframe(plan, use_container_width=True)
            st.subheader("Daily Nutrition Summary")
            st.write(summary)
            st.download_button("Download Daily Plan (CSV)", plan.to_csv(index=False).encode("utf-8"), "diet_plan.csv", "text/csv")

st.divider()
st.write("**Note:** Educational prototype only; not a substitute for professional medical advice.")
