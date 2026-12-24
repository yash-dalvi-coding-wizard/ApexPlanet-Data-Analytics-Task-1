# DATA IMMERSION & WRANGLING - TASK 1


import pandas as pd

# 1. LOADING THE DATASET 

df = pd.read_excel(
    "ApexPlanet_DataAnalytics_Dataset.xlsx",
    sheet_name="Sales_Dataset"
)

print("Dataset loaded successfully!")
print("Original rows and columns:", df.shape)

# 2. DATA QUALITY REPORT 

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE ORDER IDs:")
duplicate_rows = df[df["Order_ID"].duplicated(keep=False)]
print(duplicate_rows[["Order_ID", "Customer_ID", "Order_Date"]])

print("\nAGE SUMMARY:")
print(df["Age"].describe())

print("\nUNIT PRICE SUMMARY:")
print(df["Unit_Price"].describe())

# 3. REMOVING DUPLICATE ORDER IDs 

before = len(df)

df = df.drop_duplicates().reset_index(drop=True)

print("\nRows before duplicate removal:", before)
print("Rows after duplicate removal:", len(df))

# 4. FIXING THE MISSING AGE 

df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

median_age = df["Age"].median()

df["Age"] = df["Age"].fillna(median_age).astype(int)

print("\nMissing Age values filled. Median:", median_age)

#  5. FIXING THE MISSING CITY 

df["City"] = df["City"].fillna("Unknown")

print("Missing City values filled.")

#  6. CLEAN TEXT COLUMNS 

for col in ["Gender", "City", "Category", "Product"]:
    df[col] = df[col].astype(str).str.strip().str.title()

print("Text columns cleaned.")

#  7. FIX DATE FORMAT 

df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    errors="coerce"
)

print("Order_Date converted to date format.")

#  8. FIXING NUMERIC COLUMNS 

for col in ["Quantity", "Unit_Price", "Total_Sales"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("Numeric columns converted.")

#  9. FLAG PRICE OUTLIERS 

Q1 = df["Unit_Price"].quantile(0.25)
Q3 = df["Unit_Price"].quantile(0.75)

IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

df["Price_Outlier"] = (
    (df["Unit_Price"] < lower_bound) |
    (df["Unit_Price"] > upper_bound)
)

print("Price outliers flagged:", df["Price_Outlier"].sum())

#  10. CHECKING SALES MISMATCH 

df["Calculated_Sales"] = df["Quantity"] * df["Unit_Price"]

df["Sales_Mismatch"] = (
    (df["Total_Sales"] - df["Calculated_Sales"]).abs() > 1
)

print("Sales mismatches:", df["Sales_Mismatch"].sum())

#  11. FEATURE ENGINEERING 
def age_group(age):
    if age < 26:
        return "18-25"
    elif age < 36:
        return "26-35"
    elif age < 51:
        return "36-50"
    else:
        return "50+"

df["Age_Group"] = df["Age"].apply(age_group)

df["Order_Month"] = df["Order_Date"].dt.month
df["Order_Year"] = df["Order_Date"].dt.year
df["Order_Month_Name"] = df["Order_Date"].dt.strftime("%B")

print("New analysis columns created.")

#  12. SAVING THE CLEANED DATASET 

df.to_csv("cleaned_sales_data.csv", index=False)

df.to_excel("cleaned_sales_data.xlsx", index=False)

print("\n====================================")
print("CLEANING PROCESS COMPLETED!")
print("cleaned_sales_data.csv saved")
print("cleaned_sales_data.xlsx saved")
print("Final rows and columns:", df.shape)
print("====================================")
