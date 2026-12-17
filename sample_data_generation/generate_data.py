
import pandas as pd
import random
from datetime import date, timedelta

# Reuse the 117 extracted/source fields from your config.py

SOURCE_COLUMNS = [
    "Employee Code",
    "Employment Status",
    "Employment Type",
    "Title",
    "Employee Name",
    "First Name",
    "Middle Name",
    "Last Name",
    "Father Name",
    "Date Of Birth",
    "Gender",
    "Legal Entity",
    "Business Unit",
    "Department",
    "Vertical",
    "Sub Vertical",
    "Sub Function",
    "Legal_Entity",
    "Zone",
    "State",
    "City",
    "Location",
    "Spoke",
    "Marital Status",
    "MarriageDate",
    "Personal Email Address",
    "Office Email Address",
    "Date of Joining",
    "Group DOJ",
    "Grade",
    "Band",
    "Designation",
    "Employee Category",
    "Employee Category Type",
    "Confirmation Status",
    "L1 Manager Code",
    "L1 Manager",
    "L2 Manager Code",
    "L2 Manager",
    "HR Manager Code",
    "HR Manager",
    "Residence - Address Line 1",
    "Residence - Address Line 2",
    "Residence - Address Line 3",
    "Residence - Address Line 4",
    "Residence - Address Line 5",
    "Residence - State",
    "Residence - City",
    "Residence - Country",
    "Residence Postal Code",
    "Residence - Landline",
    "Residence - Mobile",
    "Residence - Fax",
    "Permanent - Address Line 1",
    "Permanent - Address Line 2",
    "Permanent - Address Line 3",
    "Permanent - Address Line 4",
    "Permanent - Address Line 5",
    "Permanent - State",
    "Permanent - City",
    "Permanent - Country",
    "Permanent Postal Code",
    "Permanent - Landline",
    "Permanent - Mobile",
    "Permanent - Fax",
    "BloodGroup",
    "ConfirmationDate",
    "Emergency Contact - Name",
    "Emergency Contact - Relationship",
    "Emergency Mobile Country Code",
    "Emergency Contact - Mobile Phone",
    "PF Account No",
    "PAN No",
    "Bank Name",
    "Bank AccountNo",
    "IFSC Code",
    "UAN Number",
    "Notice Period",
    "Mobile Number",
    "Date Of Resignation",
    "Final Approved LWD",
    "FoodCard No.",
    "NPSAccount No.",
    "Birth Place",
    "Religion",
    "Self-Declared State",
    "ESINo",
    "Business Designation",
    "COSTNAME",
    "Is Disability",
    "Type of Disability",
    "Management Level",
    "Name As Per Adhaar",
    "Functional Manager",
    "Function Head",
    "Practice Head",
    "Job Role",
    "Current Company Experience",
    "Total Experience",
    "Age(YY:MM)",
    "Retirement Date",
    "PFApplicable",
    "PFGrosslimit",
    "LWFApplicable",
    "ESIApplicable",
    "Aadhaar no",
    "CitizenShip",
    "Work Center",
    "EmployeeType",
    "SesaID",
    "Photo Uploaded",
    "PensionApplicable",
    "Relieving Date as Per Notice",
    "CardNumber",
    "Functional Manager Code",
    "Matrix Manager Code",
    "Matrix Manager Name"
]

random.seed(42)

FIRST_NAMES = [
    "Aarav", "Vivaan", "Aditya", "Arjun", "Ishaan",
    "Ananya", "Diya", "Ira", "Aadhya", "Saanvi",
    "Rohan", "Karan", "Neha", "Priya", "Rahul",
    "Sneha", "Meera", "Kabir", "Tanvi", "Dev"
]

LAST_NAMES = [
    "Sharma", "Patel", "Mehta", "Shah", "Verma",
    "Desai", "Iyer", "Nair", "Kapoor", "Rao",
    "Joshi", "Kulkarni", "Gupta", "Singh", "Malhotra"
]

DEPARTMENTS = [
    "Finance", "Human Resources", "Technology",
    "Operations", "Risk Management", "Marketing",
    "Employee Benefits", "Legal", "Sales"
]

LOCATIONS = [
    ("Mumbai", "Maharashtra"),
    ("Pune", "Maharashtra"),
    ("Delhi", "Delhi"),
    ("Bengaluru", "Karnataka"),
    ("Hyderabad", "Telangana"),
    ("Chennai", "Tamil Nadu"),
    ("Ahmedabad", "Gujarat"),
    ("Kolkata", "West Bengal"),
    ("Nashik", "Maharashtra"),
    ("Thane", "Maharashtra")
]

DESIGNATIONS = [
    "Analyst", "Senior Analyst", "Associate",
    "Assistant Manager", "Manager",
    "Senior Manager", "Team Lead",
    "Software Engineer", "HR Executive"
]

GRADES = ["A1", "A2", "B1", "B2", "C1", "C2"]
BANDS = ["Junior", "Middle", "Senior", "Management"]

def random_date(start_year=1990, end_year=2025):
    start = date(start_year, 1, 1)
    end = date(end_year, 12, 31)
    days = (end - start).days
    return start + timedelta(days=random.randint(0, days))

def generate_dummy_data(rows=750):

    records = []

    for i in range(1, rows + 1):

        first = random.choice(FIRST_NAMES)
        last = random.choice(LAST_NAMES)
        middle = random.choice(FIRST_NAMES)

        full_name = f"{first} {middle} {last}"

        city, state = random.choice(LOCATIONS)

        gender = random.choice(["Male", "Female"])
        dob = random_date(1965, 2003)
        joining = random_date(2015, 2026)

        marital = random.choice([
            "Single", "Married", "Divorced", "Widowed"
        ])

        manager_code = f"EMP{random.randint(1, 100):05d}"

        record = {col: "" for col in SOURCE_COLUMNS}

        record.update({

            # Employee details
            "Employee Code": f"EMP{i:06d}",
            "Employment Status": random.choice(
                ["Active", "Active", "Active", "Resigned"]
            ),
            "Employment Type": random.choice(
                ["Permanent", "Contract", "Probation"]
            ),
            "Title": "Mr." if gender == "Male" else "Ms.",
            "Employee Name": full_name,
            "First Name": first,
            "Middle Name": middle,
            "Last Name": last,
            "Father Name": f"{random.choice(FIRST_NAMES)} {last}",
            "Date Of Birth": dob.strftime("%d-%m-%Y"),
            "Gender": gender,

            # Organisation details
            "Legal Entity": "Tata Capital Limited",
            "Business Unit": random.choice([
                "Retail Finance", "Corporate Finance",
                "Housing Finance", "Employee Benefits"
            ]),
            "Department": random.choice(DEPARTMENTS),
            "Vertical": random.choice([
                "Retail", "Corporate", "Support", "Technology"
            ]),
            "Sub Vertical": random.choice([
                "North", "South", "West", "East"
            ]),
            "Sub Function": random.choice([
                "Operations", "Administration", "Development",
                "Compliance", "Employee Relations"
            ]),
            "Legal_Entity": "Tata Capital Limited",
            "Zone": random.choice([
                "West", "North", "South", "East"
            ]),
            "State": state,
            "City": city,
            "Location": city,
            "Spoke": random.choice(["Yes", "No"]),

            # Personal information
            "Marital Status": marital,
            "MarriageDate": (
                random_date(2005, 2025).strftime("%d-%m-%Y")
                if marital == "Married" else ""
            ),
            "Personal Email Address": (
                f"{first.lower()}.{last.lower()}{i}@example.com"
            ),
            "Office Email Address": (
                f"emp{i}@example.invalid"
            ),

            # Employment information
            "Date of Joining": joining.strftime("%d-%m-%Y"),
            "Group DOJ": joining.strftime("%d-%m-%Y"),
            "Grade": random.choice(GRADES),
            "Band": random.choice(BANDS),
            "Designation": random.choice(DESIGNATIONS),
            "Employee Category": random.choice([
                "Staff", "Management", "Executive"
            ]),
            "Employee Category Type": random.choice([
                "Permanent", "Full Time", "Contract"
            ]),
            "Confirmation Status": random.choice([
                "Confirmed", "Pending"
            ]),

            # Reporting managers
            "L1 Manager Code": manager_code,
            "L1 Manager": f"Manager {manager_code}",
            "L2 Manager Code": f"EMP{random.randint(1, 100):05d}",
            "L2 Manager": "Senior Manager",
            "HR Manager Code": f"HR{random.randint(1, 50):04d}",
            "HR Manager": "HR Manager",

            # Address information
            "Residence - Address Line 1": f"Flat {i}, Sample Apartments",
            "Residence - Address Line 2": f"Sector {random.randint(1, 30)}",
            "Residence - State": state,
            "Residence - City": city,
            "Residence - Country": "India",
            "Residence Postal Code": str(random.randint(400001, 799999)),
            "Residence - Mobile": f"9{random.randint(100000000, 999999999)}",

            "Permanent - Address Line 1": f"House {i}, Sample Colony",
            "Permanent - State": state,
            "Permanent - City": city,
            "Permanent - Country": "India",
            "Permanent Postal Code": str(random.randint(400001, 799999)),

            # Emergency contact
            "Emergency Contact - Name": f"{random.choice(FIRST_NAMES)} {last}",
            "Emergency Contact - Relationship": random.choice([
                "Father", "Mother", "Spouse", "Sibling"
            ]),
            "Emergency Mobile Country Code": "+91",
            "Emergency Contact - Mobile Phone": (
                f"9{random.randint(100000000, 999999999)}"
            ),

            # PF, banking and insurance-related fields
            "PF Account No": f"TEST-PF-{i:07d}",
            "PAN No": f"TESTPAN{i:06d}",
            "Bank Name": random.choice([
                "HDFC Bank", "ICICI Bank", "SBI",
                "Axis Bank", "Kotak Mahindra Bank"
            ]),
            "Bank AccountNo": f"TESTBANK{i:010d}",
            "IFSC Code": "TEST0001234",
            "UAN Number": f"TESTUAN{i:010d}",
            "ESINo": f"TESTESI{i:08d}",
            "PFApplicable": random.choice(["Yes", "No"]),
            "PFGrosslimit": random.choice(["15000", "25000", "50000"]),
            "ESIApplicable": random.choice(["Yes", "No"]),
            "LWFApplicable": random.choice(["Yes", "No"]),
            "PensionApplicable": random.choice(["Yes", "No"]),

            # Other employee information
            "Notice Period": random.choice(["30", "60", "90"]),
            "Mobile Number": f"9{random.randint(100000000, 999999999)}",
            "FoodCard No.": f"TESTFOOD{i:07d}",
            "NPSAccount No.": f"TESTNPS{i:07d}",
            "Birth Place": city,
            "Religion": random.choice([
                "Hindu", "Muslim", "Christian", "Other"
            ]),
            "Self-Declared State": state,
            "Business Designation": random.choice(DESIGNATIONS),
            "COSTNAME": f"COST-{random.randint(100, 999)}",
            "Is Disability": random.choice(["Yes", "No"]),
            "Type of Disability": "",
            "Management Level": random.choice([
                "Individual Contributor", "Manager", "Senior Manager"
            ]),
            "Name As Per Adhaar": full_name,
            "CitizenShip": "Indian",
            "Work Center": city,
            "EmployeeType": random.choice([
                "Full Time", "Contract"
            ]),
            "SesaID": f"SESA{i:07d}",
            "Photo Uploaded": random.choice(["Yes", "No"]),
            "CardNumber": f"TESTCARD{i:07d}",

        })

        records.append(record)

    df = pd.DataFrame(records, columns=SOURCE_COLUMNS)

    return df


if __name__ == "__main__":

    df = generate_dummy_data(rows=750)

    df.to_excel("dummy_employee_input.xlsx", index=False)
    df.to_csv("dummy_employee_input.csv", index=False)

    print("Dummy data generated successfully!")
    print("Total rows:", len(df))
    print("Total columns:", len(df.columns))
    print("Excel: dummy_employee_input.xlsx")
    print("CSV: dummy_employee_input.csv")
