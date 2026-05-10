import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Mechanical Converter & Density Checker",
    page_icon="🔧",
    layout="centered"
)

# ---------------- HEADER ----------------
st.markdown(
    """
    <div style="text-align:center; padding:10px;">
        <h1>🔧 Mechanical Unit Converter</h1>
        <h3>📦 Material Density Checker</h3>
        <h4>👨‍🎓 Imran Ali | Roll No: 25-ME-191</h4>
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙️ Navigation")
option = st.sidebar.radio("Select Tool", ["Unit Converter", "Density Checker"])

# ---------------- UNIT CONVERTER ----------------
length_units = {
    "Meter (m)": 1,
    "Centimeter (cm)": 0.01,
    "Millimeter (mm)": 0.001,
    "Kilometer (km)": 1000
}

mass_units = {
    "Kilogram (kg)": 1,
    "Gram (g)": 0.001
}

if option == "Unit Converter":

    st.subheader("🔧 Unit Converter")

    value = st.number_input("Enter Value", step=1.0)

    from_unit = st.selectbox("From Unit", list(length_units.keys()) + list(mass_units.keys()))
    to_unit = st.selectbox("To Unit", list(length_units.keys()) + list(mass_units.keys()))

    if st.button("Convert Now"):
        units = {**length_units, **mass_units}

        if from_unit in units and to_unit in units:
            base = value * units[from_unit]
            result = base / units[to_unit]

            st.success(f"✅ Converted Value: {result:.4f} {to_unit}")
        else:
            st.error("Invalid unit selection")

# ---------------- DENSITY CHECKER ----------------
if option == "Density Checker":

    st.subheader("📦 Material Density Calculator")

    mass = st.number_input("Mass (kg)", step=0.1)
    volume = st.number_input("Volume (m³)", step=0.1)

    if st.button("Calculate Density"):
        if volume != 0:
            density = mass / volume

            st.success(f"📊 Density = {density:.4f} kg/m³")
        else:
            st.error("❌ Volume cannot be zero")

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown("✨ Developed for Engineering Project | GitHub Ready App")
