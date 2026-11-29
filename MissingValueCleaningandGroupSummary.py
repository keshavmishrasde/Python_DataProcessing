
import pandas as pd

# Read number of records
n = int(input("Enter number of records: "))

records = []

# Read category and value
for i in range(n):
    category, value = input("Enter category and value: ").split()

    records.append({
        "category": category,
        "value": value
    })

# Create DataFrame
df = pd.DataFrame(records)

# Convert values into numeric data
df["value"] = pd.to_numeric(df["value"], errors="coerce")

# Count missing values
missing_count = df["value"].isna().sum()

# Fill missing values with category mean
df["value"] = df.groupby("category")["value"].transform(
    lambda x: x.fillna(x.mean())
)

# Display missing values filled
print("Missing Values Filled:", missing_count)

# Calculate category-wise average
summary = df.groupby("category")["value"].mean().sort_index()

print("Category Averages:")
for category, average in summary.items():
    print(f"{category}: {average:.2f}")

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("Saved: cleaned_data.csv")
