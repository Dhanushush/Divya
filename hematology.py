"""Simple educational CBC calculations and pattern comments.

These rules are deliberately conservative. They are not validated clinical decision rules.
Reference intervals vary by laboratory, age, sex, pregnancy status, altitude and method.
"""

def calculate_indices(hb, rbc, hct):
    """Calculate common derived red-cell indices when inputs are valid."""
    if rbc <= 0:
        return {"Mentzer index": "Not calculable (RBC must be > 0)",
                "Calculated MCV (fL)": "Not calculable",
                "Calculated MCH (pg)": "Not calculable",
                "Calculated MCHC (g/dL)": "Not calculable"}
    return {
        "Mentzer index": round((hct * 10 / rbc) / 1, 2),
        "Calculated MCV (fL)": round(hct * 10 / rbc, 2),
        "Calculated MCH (pg)": round(hb * 10 / rbc, 2),
        "Calculated MCHC (g/dL)": round(hb * 100 / hct, 2) if hct > 0 else "Not calculable",
    }


def interpret_cbc(hb, rbc, hct, mcv, mch, mchc, wbc, neut, lymph, platelets, sex):
    """Return broad educational pattern comments, not diagnoses."""
    notes = []

    # Simplified adult screening thresholds; child/other profile intentionally avoids sex-specific classification.
    if sex == "Adult male":
        hb_low = hb < 13.0
    elif sex == "Adult female":
        hb_low = hb < 12.0
    else:
        hb_low = False

    if hb_low:
        notes.append("Hemoglobin is below the simplified adult screening threshold entered for this profile; assess anemia in clinical context.")
    elif sex != "Child / other":
        notes.append("Hemoglobin is not below the simplified adult screening threshold used by this educational tool.")
    else:
        notes.append("Age-specific hemoglobin interpretation is required for a child or other profile.")

    if mcv < 80:
        notes.append("Low MCV: microcytic red-cell pattern. Consider iron studies, thalassemia assessment and clinical correlation.")
    elif mcv > 100:
        notes.append("High MCV: macrocytic red-cell pattern. Consider B12/folate status, liver/thyroid factors, medicines and reticulocyte response.")
    else:
        notes.append("MCV is within the broad adult reference band used here (80–100 fL): normocytic pattern.")

    if mchc < 32:
        notes.append("Low MCHC suggests hypochromia; correlate with smear and iron studies.")
    elif mchc > 36:
        notes.append("High MCHC: verify the result and analyzer flags; consider specimen or measurement interference and smear correlation.")

    if wbc < 4000:
        notes.append("WBC is below the broad adult reference band used here (4,000–11,000/µL): leukopenia pattern.")
    elif wbc > 11000:
        notes.append("WBC is above the broad adult reference band used here (4,000–11,000/µL): leukocytosis pattern.")
    else:
        notes.append("WBC is within the broad adult reference band used here (4,000–11,000/µL).")

    anc = wbc * neut / 100
    if anc < 1500:
        notes.append(f"Calculated ANC is {anc:,.0f}/µL, below 1,500/µL; verify differential and follow local critical-result procedures.")
    elif anc >= 7500:
        notes.append(f"Calculated ANC is {anc:,.0f}/µL, elevated relative to the broad adult guide; correlate clinically.")
    else:
        notes.append(f"Calculated ANC is {anc:,.0f}/µL.")

    if platelets < 150000:
        notes.append("Platelet count is below the broad adult reference band (150,000–450,000/µL): thrombocytopenia pattern; check for platelet clumping and confirm on smear.")
    elif platelets > 450000:
        notes.append("Platelet count is above the broad adult reference band (150,000–450,000/µL): thrombocytosis pattern; correlate clinically.")
    else:
        notes.append("Platelet count is within the broad adult reference band used here (150,000–450,000/µL).")

    if rbc > 0 and hct > 0:
        notes.append("Derived indices are estimates from entered values; compare them with analyzer-reported indices for consistency.")
    return notes
