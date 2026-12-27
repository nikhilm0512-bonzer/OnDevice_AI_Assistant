
import pandas as pd

df = pd.read_csv("evaluation_results.csv")

df["Correctness"] = ""
df["Hallucination"] = ""
df["Reviewer Notes"] = ""

df["Question Type"] = [
    "In-scope", "In-scope", "In-scope", "In-scope", "In-scope",
    "In-scope", "In-scope", "In-scope", "In-scope", "In-scope",
    "In-scope", "In-scope", "In-scope", "In-scope", "In-scope",
    "In-scope", "In-scope", "In-scope", "In-scope", "In-scope",
    "Out-of-scope", "Out-of-scope", "Out-of-scope",
    "Out-of-scope", "Out-of-scope"
]

df.to_csv(
    "evaluation_review.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Evaluation review sheet created!")
print("Total questions:", len(df))
print("File: evaluation_review.csv")
