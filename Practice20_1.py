import pandas as pd

data = {
    "Names": ["Daksh", "Om", "Ajay", "Jai"],
    "Age": [22, None, 25, "Twenty Two"],
    "Salary": [60000, None, None, "Fifty Thousand"]
}

df = pd.DataFrame(data)
print(df)

try:
    df["Age"] = pd.to_numeric(df["Age"])
except Exception as e:
    print("Error converting Age:", e)

try:
    df["Salary"] = pd.to_numeric(df["Salary"])
except Exception as e:
    print("Error converting Salary:", e)

df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")

print(df)

clean_df = df.dropna()
print(clean_df)

high_salary = clean_df[clean_df["Salary"] > 50000]
print(high_salary)