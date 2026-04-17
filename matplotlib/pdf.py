from fpdf import FPDF

# Step 1: Employee Data
employees = [
    {"ID": 1, "Name": "John", "Age": 25, "Department": "HR", "Salary": 50000},
    {"ID": 2, "Name": "Alice", "Age": 30, "Department": "IT", "Salary": 70000},
    {"ID": 3, "Name": "Bob", "Age": 22, "Department": "Finance", "Salary": 45000},
    {"ID": 4, "Name": "David", "Age": 35, "Department": "IT", "Salary": 80000},
    {"ID": 5, "Name": "Emma", "Age": 28, "Department": "Marketing", "Salary": 60000},
    {"ID": 6, "Name": "Liam", "Age": 32, "Department": "HR", "Salary": 55000},
    {"ID": 7, "Name": "Olivia", "Age": 27, "Department": "Finance", "Salary": 62000},
    {"ID": 8, "Name": "Noah", "Age": 29, "Department": "IT", "Salary": 75000},
    {"ID": 9, "Name": "Sophia", "Age": 26, "Department": "Marketing", "Salary": 58000},
    {"ID": 10, "Name": "Mason", "Age": 31, "Department": "Sales", "Salary": 67000},
    {"ID": 11, "Name": "Isabella", "Age": 24, "Department": "HR", "Salary": 48000},
    {"ID": 12, "Name": "James", "Age": 33, "Department": "Finance", "Salary": 72000},
    {"ID": 13, "Name": "Mia", "Age": 29, "Department": "IT", "Salary": 69000},
    {"ID": 14, "Name": "Ethan", "Age": 34, "Department": "Sales", "Salary": 77000},
    {"ID": 15, "Name": "Charlotte", "Age": 28, "Department": "Marketing", "Salary": 61000}
]

# Step 2: Take user input
search_name = input("Enter employee name: ")

# Step 3: Find employee
found = False

for emp in employees:
    if emp["Name"].lower() == search_name.lower():
        found = True
        
        # Step 4: Create PDF for that employee
        pdf = FPDF()
        pdf.add_page()
        
        pdf.set_font("Arial", size=16)
        pdf.cell(200, 10, txt="Employee Details", ln=True, align='C')
        
        pdf.ln(10)
        pdf.set_font("Arial", size=12)
        
        pdf.cell(200, 10, txt=f"Employee ID: {emp['ID']}", ln=True)
        pdf.cell(200, 10, txt=f"Name: {emp['Name']}", ln=True)
        pdf.cell(200, 10, txt=f"Age: {emp['Age']}", ln=True)
        pdf.cell(200, 10, txt=f"Department: {emp['Department']}", ln=True)
        pdf.cell(200, 10, txt=f"Salary: {emp['Salary']}", ln=True)
        
        # Save PDF with employee name
        filename = f"{emp['Name']}_details.pdf"
        pdf.output(filename)
        
        print(f"PDF created: {filename}")
        break

# Step 5: If not found
if not found:
    print("Employee not found!")