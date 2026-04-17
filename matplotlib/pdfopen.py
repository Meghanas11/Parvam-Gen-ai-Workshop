from fpdf import FPDF
import os

# Employee Data
employees = [
    {"ID": 1, "Name": "John", "Age": 25, "Department": "HR", "Salary": 50000},
    {"ID": 2, "Name": "Alice", "Age": 30, "Department": "IT", "Salary": 70000},
    {"ID": 3, "Name": "Bob", "Age": 22, "Department": "Finance", "Salary": 45000},
    {"ID": 4, "Name": "David", "Age": 35, "Department": "IT", "Salary": 80000},
    {"ID": 5, "Name": "Emma", "Age": 28, "Department": "Marketing", "Salary": 60000}
]

# Input
search_name = input("Enter employee name: ")

found = False

for emp in employees:
    if emp["Name"].lower() == search_name.lower():
        found = True
        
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
        
        filename = f"{emp['Name']}_details.pdf"
        pdf.output(filename)
        
        print(f"PDF created: {filename}")
        
        # ✅ Open PDF automatically (Windows)
        os.startfile(filename)
        
        break

if not found:
    print("Employee not found!")