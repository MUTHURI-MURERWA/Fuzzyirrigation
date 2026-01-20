import streamlit as st #used to creat a web based interface

import numpy as np # imported for numerical operations


def fuzzify(value, low_range, med_range, high_range): #converts input values into fuzzy membership values
    fuzzy = {'low': 0, 'medium': 0, 'high': 0}

    if value <= low_range[1]:
        fuzzy['low'] = 1
    elif value < med_range[0]:
        fuzzy['low'] = (med_range[0] - value) / (med_range[0] - low_range[1])

    if med_range[0] <= value <= med_range[1]:
        fuzzy['medium'] = 1
    elif low_range[1] < value < med_range[0]:
        fuzzy['medium'] = (value - low_range[1]) / (med_range[0] - low_range[1])
    elif med_range[1] < value < high_range[0]:
        fuzzy['medium'] = (high_range[0] - value) / (high_range[0] - med_range[1])

    if value >= high_range[0]:
        fuzzy['high'] = 1
    elif med_range[1] < value < high_range[0]:
        fuzzy['high'] = (value - med_range[1]) / (high_range[0] - med_range[1])

    return fuzzy


def apply_rules(moisture, temp, humidity): #implements fuzzy inference system
    rules = []

    rules.append(min(moisture['low'], temp['high'], humidity['low']) * 85)
    rules.append(min(moisture['low'], temp['high'], humidity['medium']) * 80)
    rules.append(min(moisture['low'], temp['medium'], humidity['low']) * 75)
    rules.append(min(moisture['medium'], temp['high'], humidity['low']) * 70)
    rules.append(min(moisture['medium'], temp['medium'], humidity['medium']) * 50)
    rules.append(min(moisture['medium'], temp['high'], humidity['medium']) * 55)
    rules.append(min(moisture['low'], temp['low'], humidity['high']) * 50)
    rules.append(min(moisture['high'], humidity['high']) * 20)
    rules.append(min(moisture['high'], temp['low']) * 15)
    rules.append(min(moisture['high'], temp['medium'], humidity['medium']) * 20)

    numerator = sum(rules)
    denominator = sum([r / v if v != 0 else 0 for r, v in zip(rules, [85, 80, 75, 70, 50, 55, 50, 20, 15, 20])])

    return numerator / denominator if denominator > 0 else 50 #converts the fuzzy logic to the single crip irrigation percentage


st.set_page_config(page_title="Fuzzy Irrigation System", page_icon="🌾")

st.title(" Fuzzy Logic Irrigation System")
st.markdown("*Intelligent water management for optimal crop growth*")

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    moisture = st.slider(" Soil Moisture (%)", 0, 100, 50)
with col2:
    temp = st.slider(" Temperature (°C)", 0, 50, 25)
with col3:
    humidity = st.slider(" Humidity (%)", 0, 100, 50)

st.divider()

if st.button("Calculate Irrigation Level", type="primary"):
    moisture_fuzzy = fuzzify(moisture, [0, 30], [25, 55], [50, 100])
    temp_fuzzy = fuzzify(temp, [0, 20], [15, 30], [25, 50])
    humidity_fuzzy = fuzzify(humidity, [0, 35], [30, 60], [55, 100])

    irrigation_level = apply_rules(moisture_fuzzy, temp_fuzzy, humidity_fuzzy)

    if irrigation_level < 35: #converts numerical values to human readable recommendations
        recommendation = "LOW"
    elif irrigation_level > 60:
        recommendation = "HIGH"
    else:
        recommendation = "MEDIUM"

    st.success(f"### Irrigation Recommendation: {recommendation}")
    st.metric("Irrigation Level", f"{irrigation_level:.1f}%")

    st.divider()

    st.subheader("Fuzzy Membership Values")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("**Soil Moisture**")
        st.write(f"Low: {moisture_fuzzy['low']:.2f}")
        st.write(f"Medium: {moisture_fuzzy['medium']:.2f}")
        st.write(f"High: {moisture_fuzzy['high']:.2f}")

    with col2:
        st.markdown("**Temperature**")
        st.write(f"Low: {temp_fuzzy['low']:.2f}")
        st.write(f"Medium: {temp_fuzzy['medium']:.2f}")
        st.write(f"High: {temp_fuzzy['high']:.2f}")

    with col3:
        st.markdown("**Humidity**")
        st.write(f"Low: {humidity_fuzzy['low']:.2f}")
        st.write(f"Medium: {humidity_fuzzy['medium']:.2f}")
        st.write(f"High: {humidity_fuzzy['high']:.2f}")

st.divider()
st.caption("Adjust the sliders and click Calculate to get irrigation recommendations")