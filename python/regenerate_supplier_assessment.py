# Regenerate historical assessment using original notebook scoring cells.
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
(ROOT / "python/generated").mkdir(exist_ok=True)
#Normalizing the Savings Rate
supplier_kpi = pd.DataFrame({
    "Supplier": [
        "Alpha_Inc",
        "Beta_Supplies",
        "Delta_Logistics",
        "Epsilon_Group",
        "Gamma_Co"
    ],
    "Savings_Rate": [8.08, 8.28, 7.81, 7.90, 7.79],
    "Avg_Delivery_Days": [10.74, 11.27, 10.85, 10.87, 10.19],
    "Defect_Rate": [2.25, 9.35, 14.43, 2.97, 4.96],
    "Compliance_Rate": [93.62, 75.64, 60.82, 98.19, 86.01]
})
supplier_kpi

min_savings=supplier_kpi["Savings_Rate"].min()
max_savings=supplier_kpi["Savings_Rate"].max()

supplier_kpi["Savings_Score"]=(
    (supplier_kpi["Savings_Rate"]-min_savings) /
    (max_savings-min_savings) *100
)
supplier_kpi["Savings_Score"]=supplier_kpi["Savings_Score"].round(2)

supplier_kpi[
["Supplier", "Savings_Rate", "Savings_Score"]
]

#Normalizing the delivery days
min_delivery=supplier_kpi["Avg_Delivery_Days"].min()
max_delivery=supplier_kpi["Avg_Delivery_Days"].max()

supplier_kpi["Delivery_Score"]=(
    (max_delivery-supplier_kpi["Avg_Delivery_Days"]) /
    (max_delivery-min_delivery) *100)
supplier_kpi["Delivery_Score"]=supplier_kpi["Delivery_Score"].round(2)

supplier_kpi[
["Supplier", "Avg_Delivery_Days", "Delivery_Score"]
]
    

#Normalizing the defect rate
min_defect= supplier_kpi["Defect_Rate"].min()
max_defect=supplier_kpi["Defect_Rate"].max()

supplier_kpi["Defect_Score"] = (
    (max_defect-supplier_kpi["Defect_Rate"]) /
    (max_defect-min_defect) * 100
)
supplier_kpi["Defect_Score"]=supplier_kpi["Defect_Score"].round(2)
supplier_kpi[
["Supplier", "Defect_Rate", "Defect_Score"]
]
    

#Normalizing the Compliance Rate
min_compliance = supplier_kpi["Compliance_Rate"].min()
max_compliance = supplier_kpi["Compliance_Rate"].max()

supplier_kpi["Compliance_Score"] = (
    (supplier_kpi["Compliance_Rate"] - min_compliance)
    / (max_compliance - min_compliance)
) * 100

supplier_kpi["Compliance_Score"] = supplier_kpi["Compliance_Score"].round(2)

supplier_kpi[
    ["Supplier", "Compliance_Rate", "Compliance_Score"]
]

#Build equal weight baseline
supplier_kpi["Overall_Score_Equal"]=(
    supplier_kpi["Savings_Score"]*0.25
    + supplier_kpi["Delivery_Score"] * 0.25
    + supplier_kpi["Defect_Score"] * 0.25
    + supplier_kpi["Compliance_Score"] * 0.25
)
supplier_kpi["Overall_Score_Equal"] = (
    supplier_kpi["Overall_Score_Equal"].round(2)
)
supplier_kpi[
    [
        "Supplier",
        "Savings_Score",
        "Delivery_Score",
        "Defect_Score",
        "Compliance_Score",
        "Overall_Score_Equal"
    ]
].sort_values("Overall_Score_Equal", ascending=False)

#Business-Informed Weighting
supplier_kpi["Overall_Score_Weighted"] = (
      supplier_kpi["Savings_Score"] * 0.25
    + supplier_kpi["Delivery_Score"] * 0.15
    + supplier_kpi["Defect_Score"] * 0.35
    + supplier_kpi["Compliance_Score"] * 0.25
)

supplier_kpi["Overall_Score_Weighted"] = (
    supplier_kpi["Overall_Score_Weighted"].round(2)
)
supplier_kpi[
    [
        "Supplier",
        "Savings_Score",
        "Delivery_Score",
        "Defect_Score",
        "Compliance_Score",
        "Overall_Score_Equal",
        "Overall_Score_Weighted"
    ]
].sort_values(
    "Overall_Score_Weighted",
    ascending=False
)

#Comparing the equal ranks with the weighted ranks
supplier_kpi["Rank_Equal"]=(
    supplier_kpi["Overall_Score_Equal"].rank(ascending=False, method="min")
    .astype(int)
)

supplier_kpi["Rank_Weighted"]=(
    supplier_kpi["Overall_Score_Weighted"].rank(ascending=False, method="min")
    .astype(int)
)

supplier_kpi["Rank_Change"]=(
    supplier_kpi["Rank_Equal"]-supplier_kpi["Rank_Weighted"]
)

supplier_kpi[
["Supplier",
        "Overall_Score_Equal",
        "Rank_Equal",
        "Overall_Score_Weighted",
        "Rank_Weighted",
        "Rank_Change"
    ]
].sort_values("Rank_Weighted")

#Cost-focused scenerio
supplier_kpi["Score_Cost_Focused"]=(
    supplier_kpi["Savings_Score"]*0.50
    + supplier_kpi["Delivery_Score"] * 0.20
    + supplier_kpi["Defect_Score"] * 0.15
    + supplier_kpi["Compliance_Score"] * 0.15
)

supplier_kpi["Score_Cost_Focused"] = (
    supplier_kpi["Score_Cost_Focused"].round(2)
)

supplier_kpi["Rank_Cost_Focused"]=(
    supplier_kpi["Score_Cost_Focused"].rank(ascending=False, method="min")
    .astype(int)
)
                                        

#Operations-focused scenerio
supplier_kpi["Score_Operations_Focused"]=(
    supplier_kpi["Savings_Score"] * 0.15
    + supplier_kpi["Delivery_Score"] * 0.20
    + supplier_kpi["Defect_Score"] * 0.40
    + supplier_kpi["Compliance_Score"] * 0.25
)

supplier_kpi["Score_Operations_Focused"]=(
    supplier_kpi["Score_Operations_Focused"].round(2)
)

supplier_kpi["Rank_Operations_Focused"]=(
supplier_kpi["Score_Operations_Focused"].rank(ascending=False, method="min")
.astype(int)
)

supplier_kpi[
    [
        "Supplier",
        "Rank_Equal",
        "Rank_Weighted",
        "Rank_Cost_Focused",
        "Rank_Operations_Focused"
    ]
].sort_values("Rank_Equal")

#Data-Driven Supplier Profiles
score_columns = [
    "Savings_Score",
    "Delivery_Score",
    "Defect_Score",
    "Compliance_Score"
]
supplier_kpi["Strongest_Dimension"] = (
    supplier_kpi[score_columns]
    .idxmax(axis=1)
)
supplier_kpi["Weakest_Dimension"] = (
    supplier_kpi[score_columns]
    .idxmin(axis=1)
)
supplier_kpi["Strongest_Dimension"] = (
    supplier_kpi["Strongest_Dimension"]
    .str.replace("_Score", "", regex=False)
)

supplier_kpi["Weakest_Dimension"] = (
    supplier_kpi["Weakest_Dimension"]
    .str.replace("_Score", "", regex=False)
)
supplier_kpi["Score_Spread"] = (
    supplier_kpi[score_columns].max(axis=1)
    - supplier_kpi[score_columns].min(axis=1)
).round(2)

rank_columns = [
    "Rank_Equal",
    "Rank_Weighted",
    "Rank_Cost_Focused",
    "Rank_Operations_Focused"
]

supplier_kpi["Rank_Range"] = (
    supplier_kpi[rank_columns].max(axis=1)
    - supplier_kpi[rank_columns].min(axis=1)
)

supplier_profiles = supplier_kpi[
    [
        "Supplier",
        "Overall_Score_Weighted",
        "Strongest_Dimension",
        "Weakest_Dimension",
        "Score_Spread",
        "Rank_Range"
    ]
].sort_values(
    "Overall_Score_Weighted",
    ascending=False
)

supplier_profiles

def find_dimensions(row, columns, highest=True):
    values = row[columns]

    if highest:
        target = values.max()
    else:
        target = values.min()

    dimensions = [
        column.replace("_Score", "")
        for column in columns
        if row[column] == target
    ]

    return " & ".join(dimensions)
supplier_kpi["Strongest_Dimensions"] = supplier_kpi.apply(
    lambda row: find_dimensions(
        row,
        score_columns,
        highest=True
    ),
    axis=1
)
supplier_kpi["Weakest_Dimensions"] = supplier_kpi.apply(
    lambda row: find_dimensions(
        row,
        score_columns,
        highest=False
    ),
    axis=1
)


# ============================================================
# SUPPLIER MANAGEMENT RECOMMENDATIONS
# ============================================================

# Create management recommendations based on the completed analysis
supplier_recommendations = {
    
    "Alpha_Inc": (
        "Strong all-round supplier with the lowest defect rate, strong compliance, "
        "competitive savings, and stable performance across all weighting scenarios. "
        "Consider Alpha_Inc as a candidate for preferred-supplier status while exploring "
        "opportunities to improve delivery speed."
    ),

    "Epsilon_Group": (
        "Strong quality and compliance performance but comparatively weaker savings. "
        "Consider Epsilon_Group for quality- and compliance-sensitive procurement while "
        "using future negotiations to improve commercial terms and savings."
    ),

    "Gamma_Co": (
        "Strongest delivery performance but comparatively weaker negotiated savings. "
        "Consider Gamma_Co for time-sensitive procurement while seeking improved pricing "
        "and stronger negotiated savings in future contracts."
    ),

    "Beta_Supplies": (
        "Strongest savings performance but weaker delivery, quality, and compliance results. "
        "Use Beta_Supplies selectively for cost-sensitive and lower-risk purchases while "
        "requiring improvements in operational performance before increasing strategic dependence."
    ),

    "Delta_Logistics": (
        "Weak overall supplier performance driven primarily by the highest defect rate and "
        "lowest compliance rate. Prioritize Delta_Logistics for a formal supplier-performance "
        "review and corrective-action plan. If performance does not improve, assess alternative "
        "sourcing options."
    )
}

# Add the recommendation to each supplier
supplier_kpi["Management_Recommendation"] = (
    supplier_kpi["Supplier"].map(supplier_recommendations)
)

# Build final management supplier profile table
supplier_management_profiles = supplier_kpi[
    [
        "Supplier",
        "Savings_Rate",
        "Avg_Delivery_Days",
        "Defect_Rate",
        "Compliance_Rate",
        "Overall_Score_Weighted",
        "Strongest_Dimensions",
        "Weakest_Dimensions",
        "Rank_Range",
        "Management_Recommendation"
    ]
].sort_values(
    "Overall_Score_Weighted",
    ascending=False
)

# Display final supplier management profile
supplier_management_profiles

supplier_kpi[['Supplier', 'Savings_Rate', 'Avg_Delivery_Days', 'Defect_Rate', 'Compliance_Rate', 'Savings_Score', 'Delivery_Score', 'Defect_Score', 'Compliance_Score', 'Overall_Score_Equal', 'Overall_Score_Weighted', 'Rank_Equal', 'Rank_Weighted', 'Rank_Change', 'Score_Cost_Focused', 'Rank_Cost_Focused', 'Score_Operations_Focused', 'Rank_Operations_Focused', 'Score_Spread', 'Rank_Range', 'Strongest_Dimensions', 'Weakest_Dimensions', 'Management_Recommendation']].to_csv(ROOT / "python/generated/MapleCore_Supplier_Performance.csv", index=False)
