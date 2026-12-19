import streamlit as st

st.set_page_config(page_title="Gas Laws Calculator", page_icon="⚗️", layout="centered")

st.title("⚗️ Gas Laws Calculator")
st.caption("Interactive solver for Boyle's, Charles's, Gay-Lussac's, and Ideal Gas Laws")

# Constants
R = 0.082057  # L·atm/(mol·K)

law = st.sidebar.selectbox(
    "Choose a Gas Law",
    ["Boyle's Law", "Charles's Law", "Gay-Lussac's Law", "Ideal Gas Law"]
)

st.sidebar.markdown("---")
st.sidebar.info("Temperatures are handled in Kelvin. You can enter °C and it will convert automatically.")

# ========== Boyle's Law ==========
if law == "Boyle's Law":
    st.header("Boyle's Law")
    with st.expander("📖 Notes", expanded=False):
        st.markdown("""
        **Boyle's Law** states that for a fixed amount of gas at constant temperature,  
        pressure and volume are inversely proportional.
        
        **Formula:** \( P_1 \times V_1 = P_2 \times V_2 \)
        
        **Conditions:** Constant temperature (isothermal) and constant amount of gas (\( n \)).
        
        **Units:** Pressure and volume must be consistent (e.g., atm and L).
        
        **Example:** If pressure doubles, volume halves.
        """)

    st.subheader("Solve for one variable")
    unknown = st.selectbox("Which variable do you want to solve for?", ["P1", "V1", "P2", "V2"])

    col1, col2 = st.columns(2)
    with col1:
        if unknown != "P1":
            p1 = st.number_input("P1 (pressure)", min_value=0.0001, value=1.0, format="%.4f")
        if unknown != "V1":
            v1 = st.number_input("V1 (volume)", min_value=0.0001, value=1.0, format="%.4f")
    with col2:
        if unknown != "P2":
            p2 = st.number_input("P2 (pressure)", min_value=0.0001, value=2.0, format="%.4f")
        if unknown != "V2":
            v2 = st.number_input("V2 (volume)", min_value=0.0001, value=0.5, format="%.4f")

    if st.button("Calculate", type="primary"):
        try:
            if unknown == "P1":
                result = (p2 * v2) / v1
                st.success(f"**P1 = {result:.4f}**")
            elif unknown == "V1":
                result = (p2 * v2) / p1
                st.success(f"**V1 = {result:.4f}**")
            elif unknown == "P2":
                result = (p1 * v1) / v2
                st.success(f"**P2 = {result:.4f}**")
            elif unknown == "V2":
                result = (p1 * v1) / p2
                st.success(f"**V2 = {result:.4f}**")
        except Exception as e:
            st.error("Please enter valid positive numbers.")

# ========== Charles's Law ==========
elif law == "Charles's Law":
    st.header("Charles's Law")
    with st.expander("📖 Notes", expanded=False):
        st.markdown("""
        **Charles's Law** states that for a fixed amount of gas at constant pressure,  
        volume and absolute temperature are directly proportional.
        
        **Formula:** \( V_1 / T_1 = V_2 / T_2 \)
        
        **Conditions:** Constant pressure and constant amount of gas (\( n \)).
        
        **Temperatures MUST be in Kelvin.**
        
        **Units:** Volume consistent (e.g., L).
        """)

    st.subheader("Solve for one variable")
    unknown = st.selectbox("Which variable do you want to solve for?", ["V1", "T1", "V2", "T2"])

    def get_temp(label, key):
        unit = st.radio(f"{label} unit", ["Kelvin", "Celsius"], horizontal=True, key=key)
        val = st.number_input(f"{label}", value=273.15 if unit == "Celsius" else 300.0, format="%.2f", key=key+"_val")
        return val + 273.15 if unit == "Celsius" else val

    col1, col2 = st.columns(2)
    with col1:
        if unknown != "V1":
            v1 = st.number_input("V1 (volume)", min_value=0.0001, value=1.0, format="%.4f")
        if unknown != "T1":
            t1 = get_temp("T1", "t1")
    with col2:
        if unknown != "V2":
            v2 = st.number_input("V2 (volume)", min_value=0.0001, value=2.0, format="%.4f")
        if unknown != "T2":
            t2 = get_temp("T2", "t2")

    if st.button("Calculate", type="primary"):
        try:
            if unknown == "V1":
                result = v2 * (t1 / t2)
                st.success(f"**V1 = {result:.4f}**")
            elif unknown == "T1":
                result = t2 * (v1 / v2)
                st.success(f"**T1 = {result:.2f} K**")
            elif unknown == "V2":
                result = v1 * (t2 / t1)
                st.success(f"**V2 = {result:.4f}**")
            elif unknown == "T2":
                result = t1 * (v2 / v1)
                st.success(f"**T2 = {result:.2f} K**")
        except Exception as e:
            st.error("Please enter valid numbers (temperatures above absolute zero).")

# ========== Gay-Lussac's Law ==========
elif law == "Gay-Lussac's Law":
    st.header("Gay-Lussac's Law")
    with st.expander("📖 Notes", expanded=False):
        st.markdown("""
        **Gay-Lussac's Law** (or Amontons's Law) states that for a fixed amount of gas  
        at constant volume, pressure and absolute temperature are directly proportional.
        
        **Formula:** \( P_1 / T_1 = P_2 / T_2 \)
        
        **Conditions:** Constant volume and constant amount of gas (\( n \)).
        
        **Temperatures MUST be in Kelvin.**
        
        **Units:** Pressure consistent (e.g., atm).
        """)

    st.subheader("Solve for one variable")
    unknown = st.selectbox("Which variable do you want to solve for?", ["P1", "T1", "P2", "T2"])

    def get_temp(label, key):
        unit = st.radio(f"{label} unit", ["Kelvin", "Celsius"], horizontal=True, key=key)
        val = st.number_input(f"{label}", value=273.15 if unit == "Celsius" else 300.0, format="%.2f", key=key+"_val")
        return val + 273.15 if unit == "Celsius" else val

    col1, col2 = st.columns(2)
    with col1:
        if unknown != "P1":
            p1 = st.number_input("P1 (pressure)", min_value=0.0001, value=1.0, format="%.4f")
        if unknown != "T1":
            t1 = get_temp("T1", "t1")
    with col2:
        if unknown != "P2":
            p2 = st.number_input("P2 (pressure)", min_value=0.0001, value=2.0, format="%.4f")
        if unknown != "T2":
            t2 = get_temp("T2", "t2")

    if st.button("Calculate", type="primary"):
        try:
            if unknown == "P1":
                result = p2 * (t1 / t2)
                st.success(f"**P1 = {result:.4f}**")
            elif unknown == "T1":
                result = t2 * (p1 / p2)
                st.success(f"**T1 = {result:.2f} K**")
            elif unknown == "P2":
                result = p1 * (t2 / t1)
                st.success(f"**P2 = {result:.4f}**")
            elif unknown == "T2":
                result = t1 * (p2 / p1)
                st.success(f"**T2 = {result:.2f} K**")
        except Exception as e:
            st.error("Please enter valid numbers.")

# ========== Ideal Gas Law ==========
elif law == "Ideal Gas Law":
    st.header("Ideal Gas Law")
    with st.expander("📖 Notes", expanded=False):
        st.markdown("""
        The **Ideal Gas Law** relates pressure, volume, amount of gas, and temperature.
        
        **Formula:** \( P \times V = n \times R \times T \)
        
        **Where:**
        - \( P \) = pressure
        - \( V \) = volume
        - \( n \) = moles of gas
        - \( T \) = temperature in Kelvin
        - \( R \) = gas constant = **0.082057 L·atm/(mol·K)**
        
        **Conditions:** Ideal gas behavior (low pressure, high temperature approximations).
        
        **Units must match R:** P in atm, V in L, n in mol, T in K.
        """)

    st.subheader("Solve for one variable")
    unknown = st.selectbox("Which variable do you want to solve for?", ["P (pressure)", "V (volume)", "n (moles)", "T (temperature)"])

    def get_temp(label="T"):
        unit = st.radio(f"{label} unit", ["Kelvin", "Celsius"], horizontal=True, key="ideal_temp")
        val = st.number_input(label, value=273.15 if unit == "Celsius" else 298.15, format="%.2f", key="ideal_temp_val")
        return val + 273.15 if unit == "Celsius" else val

    col1, col2 = st.columns(2)
    with col1:
        if "P" not in unknown:
            p = st.number_input("P (atm)", min_value=0.0001, value=1.0, format="%.4f")
        if "V" not in unknown:
            v = st.number_input("V (L)", min_value=0.0001, value=22.4, format="%.4f")
    with col2:
        if "n" not in unknown:
            n = st.number_input("n (mol)", min_value=0.0001, value=1.0, format="%.4f")
        if "T" not in unknown:
            t = get_temp("T")

    if st.button("Calculate", type="primary"):
        try:
            if "P" in unknown:
                result = (n * R * t) / v
                st.success(f"**P = {result:.4f} atm**")
            elif "V" in unknown:
                result = (n * R * t) / p
                st.success(f"**V = {result:.4f} L**")
            elif "n" in unknown:
                result = (p * v) / (R * t)
                st.success(f"**n = {result:.4f} mol**")
            elif "T" in unknown:
                result = (p * v) / (n * R)
                st.success(f"**T = {result:.2f} K**")
        except Exception as e:
            st.error("Please enter valid positive numbers.")

st.sidebar.markdown("---")
st.sidebar.markdown("Made for easy sharing with classmates 🧪")
st.sidebar.markdown("**Developer:** Russell Adjetey Sowah")
