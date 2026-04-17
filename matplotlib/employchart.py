import matplotlib.pyplot as plt

# Employee Data
names = ["John", "Alice", "Bob", "David", "Emma"]
ages = [25, 30, 22, 35, 28]
salaries = [85000, 90000, 78000, 88000, 92000]

# ------------------ Bar Chart ------------------
plt.bar(names, salaries, color='skyblue')
plt.title("Employee Salary Bar Chart")
plt.xlabel("Employee Name")
plt.ylabel("Salary")
plt.show()

# ------------------ Pie Chart ------------------
plt.pie(salaries, labels=names, autopct="%1.1f%%")
plt.title("Salary Distribution")
plt.show()

# ------------------ Scatter Plot ------------------
plt.scatter(ages, salaries, color='green')
plt.title("Age vs Salary")
plt.xlabel("Age")
plt.ylabel("Salary")
plt.show()

# ------------------ Histogram ------------------
plt.hist(salaries, bins=5, color='orange')
plt.title("Salary Distribution Histogram")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.show()