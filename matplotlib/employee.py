import pandas as pd

# Step 1: Create Employee Data (converted from student data)
data = {
    "Employee_Name": ["John", "Alice", "Bob", "David", "Emma"],
    "Age": [25, 30, 22, 35, 28],
    "Salary": [85000, 90000, 78000, 88000, 92000]
}

# Step 2: Create DataFrame
df = pd.DataFrame(data)

# Step 3: Save as employee.csv
df.to_csv("employee.csv", index=False)
print("employee.csv file created successfully!")

# Step 4: Read and display
df = pd.read_csv("employee.csv")

print("\n--- Employee Data ---")
print(df)