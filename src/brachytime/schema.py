"""Input feature definitions for Brachy-Time."""


# ============================================================
# 1. NUMERICAL PREDICTORS
# ============================================================

NUMERIC_FEATURES = (
    "agedx",
    "median household income",
    "RTdistance",
    "Distance-VCU",
    "bmi",
    "Rx dose EBRT (Gy)",
    "Rx dose BT (Gy)",
    "# of EBRT fx's",
    "# of BT fx's",
    "diagnosis to RT start",
)


# ============================================================
# 2. CATEGORICAL PREDICTORS
# ============================================================

CATEGORY_OPTIONS = {
    "race": (0, 1, 2, 3),
    "ethnicity": (0, 1, 2),
    "marital status": (1, 2, 3, 4, 5),
    "language": (1, 2),
    "insurance": (1, 2, 3),
    "employment": (1, 2, 3, 4),
    "RT location": (0, 1),
    "geography": (1, 2),
    "diabetes": (0, 1),
    "htn": (0, 1),
    "tobacco": (1, 2, 3, 4),
    "CCI": (0, 1, 2),
    "histology": (1, 2, 3),
    "FIGO stage + letter": (
        "1.2",
        "2.1",
        "2.2",
        "3.1",
        "3.2",
        "3.3",
        "4.1",
    ),
    "chemotype_grp": (0, 1, 2),
    "EBRT type": (0, 1, 2),
    "RT start month": (1, 2, 3, 4),
    "Emergency contact": (0, 1, 2, 3, 4),
}

CATEGORICAL_FEATURES = tuple(CATEGORY_OPTIONS)


# ============================================================
# 3. COMPLETE MODEL FEATURE ORDER
# ============================================================

FEATURES = NUMERIC_FEATURES + CATEGORICAL_FEATURES

NUMBER_OF_FEATURES = len(FEATURES)


# ============================================================
# 4. USER INTERFACE GROUPS
# ============================================================

FEATURE_GROUPS = {

    "Demographics": (
        "agedx",
        "race",
        "ethnicity",
        "marital status",
        "language",
    ),

    "Socioeconomic and support factors": (
        "median household income",
        "insurance",
        "employment",
        "Emergency contact",
    ),

    "Geographic factors": (
        "RTdistance",
        "Distance-VCU",
        "RT location",
        "geography",
    ),

    "Clinical characteristics": (
        "bmi",
        "diabetes",
        "htn",
        "tobacco",
        "CCI",
        "histology",
        "FIGO stage + letter",
    ),

    "Treatment characteristics": (
        "Rx dose EBRT (Gy)",
        "Rx dose BT (Gy)",
        "# of EBRT fx's",
        "# of BT fx's",
        "diagnosis to RT start",
        "chemotype_grp",
        "EBRT type",
        "RT start month",
    ),
}
