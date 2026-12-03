import streamlit as st
import pandas as pd
from hematology import interpret_cbc, calculate_indices

st.set_page_config(page_title="AI Hematology Assistant", page_icon="🩸", layout="wide")

st.title("🩸 AI Hematology Assistant")
st.caption("Educational CBC analysis and hematology learning tool — not a diagnostic system.")

with st.sidebar:
    st.header("Patient details")
    age = st.number_input("Age (years)", min_value=0, max_value=120, value=25)
    sex = st.selectbox("Reference profile", ["Adult male", "Adult female", "Child / other"])
    st.info("Use the reference intervals supplied by your laboratory. Ranges vary by age, sex, method and analyzer.")

st.subheader("Complete blood count (CBC)")
c1, c2, c3 = st.columns(3)
with c1:
    hb = st.number_input("Hemoglobin (g/dL)", min_value=0.0, max_value=30.0, value=13.5, step=0.1)
    rbc = st.number_input("RBC count (million/µL)", min_value=0.0, max_value=15.0, value=4.8, step=0.1)
    hct = st.number_input("Hematocrit / PCV (%)", min_value=0.0, max_value=90.0, value=40.0, step=0.1)
with c2:
    mcv = st.number_input("MCV (fL)", min_value=0.0, max_value=200.0, value=85.0, step=0.1)
    mch = st.number_input("MCH (pg)", min_value=0.0, max_value=80.0, value=28.0, step=0.1)
    mchc = st.number_input("MCHC (g/dL)", min_value=0.0, max_value=60.0, value=33.0, step=0.1)
with c3:
    wbc = st.number_input("Total WBC count (/µL)", min_value=0, max_value=300000, value=7500, step=100)
    neut = st.number_input("Neutrophils (%)", min_value=0.0, max_value=100.0, value=60.0, step=0.5)
    lymph = st.number_input("Lymphocytes (%)", min_value=0.0, max_value=100.0, value=30.0, step=0.5)

c4, c5, c6 = st.columns(3)
with c4:
    mono = st.number_input("Monocytes (%)", min_value=0.0, max_value=100.0, value=6.0, step=0.5)
with c5:
    eos = st.number_input("Eosinophils (%)", min_value=0.0, max_value=100.0, value=3.0, step=0.5)
with c6:
    baso = st.number_input("Basophils (%)", min_value=0.0, max_value=100.0, value=1.0, step=0.5)
platelets = st.number_input("Platelet count (/µL)", min_value=0, max_value=2000000, value=250000, step=5000)

if st.button("Analyze CBC", type="primary", use_container_width=True):
    differential_sum = neut + lymph + mono + eos + baso
    if abs(differential_sum - 100) > 2:
        st.warning(f"White-cell differential totals {differential_sum:.1f}%, not approximately 100%. Check the entered values.")
    result = interpret_cbc(
        hb=hb, rbc=rbc, hct=hct, mcv=mcv, mch=mch, mchc=mchc,
        wbc=wbc, neut=neut, lymph=lymph, platelets=platelets, sex=sex
    )
    st.subheader("Interpretation")
    for item in result:
        st.write("• " + item)

    indices = calculate_indices(hb, rbc, hct)
    st.subheader("Calculated indices")
    st.dataframe(pd.DataFrame([indices]), use_container_width=True, hide_index=True)

    anc = wbc * neut / 100
    st.metric("Calculated absolute neutrophil count (ANC)", f"{anc:,.0f} /µL")
    st.caption("ANC is calculated from total WBC × neutrophil percentage. Confirm with the laboratory report.")

st.divider()
st.subheader("Learning corner")
with st.expander("Common red-cell indices"):
    st.markdown("""
    - **MCV:** average red-cell volume; helps classify microcytic, normocytic and macrocytic patterns.
    - **MCH:** average hemoglobin amount per red cell.
    - **MCHC:** average hemoglobin concentration in packed red cells.
    - **RDW:** variation in red-cell size; interpret alongside the blood film and other indices.
    """)
with st.expander("Peripheral smear checklist"):
    st.markdown("""
    Review red-cell size, shape, colour, inclusions and arrangement; white-cell morphology and differential;
    and platelet number, size and clumping. Correlate findings with clinical details and analyzer flags.
    """)

st.warning(
    "For education and preliminary pattern recognition only. This application does not diagnose disease, "
    "recommend treatment, or replace a qualified clinician, hematopathologist, laboratory SOP, or verified analyzer result."
)
