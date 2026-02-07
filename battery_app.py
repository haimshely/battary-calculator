import streamlit as st

st.set_page_config(page_title="מחשבון סוללות מקצועי", layout="centered")
st.title("🔋 מחשבון קיבולת סוללה")

# בחירת סוג הסוללה
battery_type = st.selectbox(
    "בחר סוג סוללה:",
    ["LiFePO4 (ליתיום ברזל)", "Li-ion (ליתיום יון רגיל)", "Lead-Acid (עופרת-חומצה)"]
)

# בחירת כמות תאים בסדרה (S) - חשוב למלגזות
num_cells = st.number_input("כמות תאים בסדרה (למשל 1, 4, 16):", min_value=1, value=1)

# נתונים לליתיום ברזל (לפי הטבלה שצילמת)
lifepo4_data = {
    3.65: 100, 3.40: 90, 3.35: 80, 3.32: 70, 3.28: 60, 
    3.25: 50, 3.22: 40, 3.18: 30, 3.10: 20, 2.90: 10, 2.50: 0
}

# נתונים לליתיום יון רגיל (4.2V מלא)
li_ion_data = {
    4.20: 100, 4.10: 90, 4.05: 80, 3.97: 70, 3.91: 60,
    3.85: 50, 3.79: 40, 3.73: 30, 3.65: 20, 3.50: 10, 3.00: 0
}

# נתונים לעופרת-חומצה (12V מחולק ל-6 תאים)
lead_acid_data = {
    2.12: 100, 2.10: 90, 2.08: 80, 2.05: 70, 2.03: 60,
    2.02: 50, 2.00: 40, 1.98: 30, 1.97: 20, 1.95: 10, 1.93: 0
}

# הגדרת ספי מתח נמוך לאזהרות
low_voltage_thresholds = {
    "LiFePO4 (ליתיום ברזל)": 2.80,
    "Li-ion (ליתיום יון רגיל)": 3.20,
    "Lead-Acid (עופרת-חומצה)": 1.95
}

# בחירת מאגר הנתונים הנכון
if battery_type == "LiFePO4 (ליתיום ברזל)":
    current_data = lifepo4_data
elif battery_type == "Li-ion (ליתיום יון רגיל)":
    current_data = li_ion_data
else:
    current_data = lead_acid_data

st.divider()

# הזנת מתח
v_measured = st.number_input(f"הזן מתח נמדד למארז (V):", step=0.01, format="%.2f")

if v_measured > 0:
    v_per_cell = v_measured / num_cells
    
    # מציאת הערך הקרוב ביותר
    closest_v = min(current_data.keys(), key=lambda x: abs(x - v_per_cell))
    percentage = current_data[closest_v]
    
    # בדיקת אזהרת מתח נמוך
    threshold = low_voltage_thresholds[battery_type]
    if v_per_cell < threshold:
        st.error(f"⚠️ אזהרה: מתח נמוך מדי ({v_per_cell:.2f}V לתא)! סכנה לסוללה.")
        color = "inverse" # צבע אדום ב-metric
    else:
        color = "normal"

    # תצוגת התוצאה
    st.metric(label="קיבולת משוערת", value=f"{percentage}%", delta_color=color)
    st.write(f"מתח ממוצע לתא: **{v_per_cell:.3f}V**")

# הצגת הטבלה של הסוג שנבחר
with st.expander("צפה בטבלת ערכי הייחוס המלאה"):
    st.table([{"מתח לתא (V)": k, "קיבולת (%)": v} for k, v in current_data.items()])