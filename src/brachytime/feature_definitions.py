"""Human-readable predictor definitions for Brachy-Time."""

# ============================================================
# 1. CATEGORICAL LABELS
# ============================================================

CATEGORY_LABELS = {

    "race": {
        0: "White",
        1: "Black or African American",
        2: "Other",
        3: "Unknown",
    },

    "ethnicity": {
        0: "Not Hispanic or Latino",
        1: "Hispanic or Latino",
        2: "Unknown",
    },

    "marital status": {
        1: "Widowed",
        2: "Married",
        3: "Divorced",
        4: "Single",
        5: "Unknown",
    },

    "language": {
        1: "English",
        2: "Spanish",
    },

    "insurance": {
        1: "Private",
        2: "Federal",
        3: "None",
    },

    "employment": {
        1: "Employed",
        2: "Not employed",
        3: "Retired",
        4: "Unknown",
    },

    "RT location": {
        0: "Split treatment",
        1: "VCU",
    },

    "geography": {
        1: "Urban",
        2: "Rural",
    },

    "diabetes": {
        0: "No",
        1: "Yes",
    },

    "htn": {
        0: "No",
        1: "Yes",
    },

    "tobacco": {
        1: "Current",
        2: "Former",
        3: "Never",
        4: "Unknown",
    },

    "CCI": {
        0: "Low (0–3)",
        1: "Moderate (4–7)",
        2: "High (8–11)",
    },

    "histology": {
        1: "Squamous",
        2: "Adenocarcinoma",
        3: "Other",
    },

    "FIGO stage + letter": {
        "1.2": "IB",
        "2.1": "IIA",
        "2.2": "IIB",
        "3.1": "IIIA",
        "3.2": "IIIB",
        "3.3": "IIIC",
        "4.1": "IVA",
    },

    # Confirm the processed grouping against the original
    # chemotherapy coding before public deployment.
    "chemotype_grp": {
        0: "None",
        1: "Cisplatin",
        2: "Other",
    },

    "EBRT type": {
        0: "Unknown",
        1: "IMRT",
        2: "3DCRT",
    },

    "RT start month": {
        1: "Spring (Mar–May)",
        2: "Summer (Jun–Aug)",
        3: "Fall (Sep–Nov)",
        4: "Winter (Dec–Feb)",
    },

    "Emergency contact": {
        0: "None on file",
        1: "Spouse or partner",
        2: "Family member",
        3: "Friend",
        4: "Other",
    },
}


# ============================================================
# 2. PREDICTOR DISPLAY NAMES
# ============================================================

FEATURE_LABELS = {

    # Demographics
    "agedx": "Age at diagnosis",
    "race": "Race",
    "ethnicity": "Ethnicity",
    "marital status": "Marital status",
    "language": "Preferred language",

    # Socioeconomic and support factors
    "median household income": "Median household income",
    "insurance": "Insurance status",
    "employment": "Employment status",
    "Emergency contact": "Emergency contact",

    # Geographic factors
    "RTdistance": "RT distance",
    "Distance-VCU": "Distance to VCU",
    "RT location": "Radiotherapy location",
    "geography": "Geographic classification",

    # Clinical characteristics
    "bmi": "BMI category",
    "diabetes": "Diabetes",
    "htn": "Hypertension",
    "tobacco": "Tobacco use before diagnosis",
    "CCI": "Charlson comorbidity index",
    "histology": "Histology",
    "FIGO stage + letter": "FIGO stage",

    # Treatment characteristics
    "Rx dose EBRT (Gy)": "Prescribed EBRT dose (Gy)",
    "Rx dose BT (Gy)": "Prescribed brachytherapy dose (Gy)",
    "# of EBRT fx's": "Planned EBRT fractions",
    "# of BT fx's": "Planned brachytherapy fractions",
    "diagnosis to RT start": "Time from diagnosis to RT start",
    "chemotype_grp": "Chemotherapy type",
    "EBRT type": "EBRT technique",
    "RT start month": "Season of RT initiation",
}


# ============================================================
# 3. NUMERICAL INPUT CONTROL SETTINGS
# ============================================================
#
# Ranges represent the observed development-cohort values.
# Initial values represent the development-cohort medians.
# These are research settings, not clinical recommendations.
#
# ============================================================

NUMERIC_CONTROLS = {

    "agedx": {
        "control": "slider",
        "min_value": 22,
        "max_value": 91,
        "value": 54,
        "step": 1,
    },

    "median household income": {
        "control": "number_input",
        "min_value": 36179,
        "max_value": 157897,
        "value": 89247,
        "step": 1,
    },

    "RTdistance": {
        "control": "number_input",
        "min_value": 0.5,
        "max_value": 113.0,
        "value": 17.8,
        "step": 0.1,
    },

    "Distance-VCU": {
        "control": "number_input",
        "min_value": 1.9,
        "max_value": 189.0,
        "value": 53.8,
        "step": 0.1,
    },

    "Rx dose EBRT (Gy)": {
        "control": "number_input",
        "min_value": 13.2,
        "max_value": 60.0,
        "value": 45.0,
        "step": 0.1,
    },

    "Rx dose BT (Gy)": {
        "control": "number_input",
        "min_value": 0.0,
        "max_value": 30.0,
        "value": 28.0,
        "step": 0.1,
    },

    "# of EBRT fx's": {
        "control": "slider",
        "min_value": 6,
        "max_value": 30,
        "value": 25,
        "step": 1,
    },

    "# of BT fx's": {
        "control": "slider",
        "min_value": 0,
        "max_value": 5,
        "value": 4,
        "step": 1,
    },

    "diagnosis to RT start": {
        "control": "number_input",
        "min_value": 1,
        "max_value": 271,
        "value": 56,
        "step": 1,
    },
}


# ============================================================
# 4. BMI CATEGORY CONTROL
# ============================================================
#
# BMI is displayed as a categorical selection in the UI
# but remains a numerical predictor in the trained models.
#
# The original coding key is retained.
# The boundary at exactly BMI = 30 requires clarification.
#
# ============================================================

BMI_LABELS = {
    0: "Below 18.5",
    1: "18.5–24.9",
    2: "25.0–29.9",
    3: "Above 30",
    4: "Unknown",
}
