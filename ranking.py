

import pandas as pd
import matplotlib.pyplot as plt

# NIRF 2025 published overall scores.
# These are selected institutions from the official University category.
# Verify institutional status before describing the subset as private-only.

data = [
    ["Manipal Academy of Higher Education", "Manipal", "Karnataka", 69.25, 3],
    ["BITS Pilani", "Pilani", "Rajasthan", 67.24, 7],
    ["Amrita Vishwa Vidyapeetham", "Coimbatore", "Tamil Nadu", 67.05, 8],
    ["UPES", "Dehradun", "Uttarakhand", 54.44, 45],
    ["Dr. D. Y. Patil Vidyapeeth", "Pune", "Maharashtra", 54.90, 41],
    ["Graphic Era University", "Dehradun", "Uttarakhand", 53.92, 48],
    ["Datta Meghe Institute", "Wardha", "Maharashtra", 53.91, 49],
    ["NMIMS", "Mumbai", "Maharashtra", 52.54, 52],
    ["Sathyabama Institute", "Chennai", "Tamil Nadu", 52.52, 53],
    ["IIIT Hyderabad", "Hyderabad", "Telangana", 52.34, 55],
    ["Shiv Nadar University", "Gautam Buddha Nagar", "Uttar Pradesh", 52.18, 57],
    ["Manipal University Jaipur", "Jaipur", "Rajasthan", 51.57, 58],
    ["Bharati Vidyapeeth", "Pune", "Maharashtra", 51.37, 59],
    ["Sri Ramachandra Institute", "Chennai", "Tamil Nadu", 51.35, 60],
    ["Chettinad Academy", "Chengalpattu", "Tamil Nadu", 51.06, 61],
    ["Jain University", "Bengaluru", "Karnataka", 50.95, 62],
    ["Christ University", "Bengaluru", "Karnataka", 50.92, 63],
    ["Sri Balaji Vidyapeeth", "Puducherry", "Puducherry", 50.46, 67],
    ["Banasthali Vidyapith", "Banasthali", "Rajasthan", 50.65, 66],
    ["Shoolini University", "Solan", "Himachal Pradesh", 50.16, 69],
    ["Vignan's Foundation", "Guntur", "Andhra Pradesh", 50.06, 70],
]

df = pd.DataFrame(
    data,
    columns=["University", "City", "State", "NIRF_Score", "NIRF_Rank"]
)

# NIRF's overall score is used as the comparison score.
df["Prototype_Score"] = df["NIRF_Score"]

df = df.sort_values(
    by="Prototype_Score",
    ascending=False
).reset_index(drop=True)

df["Prototype_Rank"] = df.index + 1

# Save complete ranking
df.to_csv("university_rankings.csv", index=False)

# Display top five
print("\nTOP UNIVERSITIES — NIRF 2025 SCORE-BASED PROTOTYPE\n")
print(
    df[["Prototype_Rank", "University", "City",
        "Prototype_Score"]].head(5).to_string(index=False)
)

print("\nTotal institutions:", len(df))
print("Saved: university_rankings.csv")

# Visualize top five
top5 = df.head(5).sort_values("Prototype_Score")

plt.figure(figsize=(10, 5))
plt.barh(top5["University"], top5["Prototype_Score"])
plt.xlabel("NIRF 2025 Overall Score")
plt.title("Top 5 Institutions — Ranking Prototype")
plt.tight_layout()
plt.savefig("top5_universities.png")
plt.show()
