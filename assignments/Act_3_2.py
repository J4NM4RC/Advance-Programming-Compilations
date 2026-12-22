class Employee:
    def __init__(self, employee_id, employee_name, hourly_rate, hours_worked, loans, deductions, net_pay):
        self.employee_id = employee_id
        self.employee_name = employee_name
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked
        self.loans = loans
        self.deductions = deductions
        self.net_pay = net_pay

        self.calculate_payroll()

    def calculate_payroll(self):
        gross_pay =  self.hours_worked * self.hourly_rate # Can you explain to me what is a gross pay
        total_deduction = self.deductions + self.loans
        net_pay = gross_pay - total_deduction
        self.display_data(gross_pay, total_deduction, net_pay)

    # Method to display all inputted data
    def display_data(self,gross_pay, total_deduction, net_pay):
        print(f"{"=" * 20}PAYROLL SUMMARY{"=" * 20}")
        print(f"\n{"="*20}Employee's Data{"="*20}")
        print(f"Employee's Id: {self.employee_id}")
        print(f"Employee's Name: {self.employee_name}")
        print(f"Hourly Rate: {self.hourly_rate}")
        print(f"Hours Worked: {self.hours_worked}")
        print(f"Loans: {self.loans}")
        print(f"Deductions: {self.deductions}")
        print(f"Net Pay: {self.net_pay}")
        print(f"{"=" * 50}")
        print(f"Gross Pay: {gross_pay}")
        print(f"Total Deductions: {total_deduction}")
        print(f"Net Pay: {net_pay}")

def get_employee_data():
    print(f"{"="*20}SALARY CALCULATOR{"="*20}")
    while True:
        try:
            employee_id = input("Enter Employee Id (e.g. 2023-200479): ")

            if not employee_id:
                print("Error! This entry cannot be empty.")
                continue

            employee_name = str(input("Enter Employee Name (SN, GN MI): ")).title()

            if not employee_id:
                print("Error! This entry cannot be empty.")
                continue

            if employee_name.isnumeric():
                print("Invalid Input!")
                continue

            hourly_rate = input("Enter Hourly Rate: ")

            if not hourly_rate:
                print("Error! This entry cannot be empty.")
                continue

            hours_worked = input("Enter Hours Worked during the 15 day period: ")

            if not hours_worked:
                print("Error! This entry cannot be empty.")
                continue

            loans = input("Enter Loans (Type 'N/A' if not applicable): ")
            if not loans:
                print("Error! This entry cannot be empty.")
                continue

            deductions = input("Enter Deductions: ")
            if not deductions:
                print("Error! This entry cannot be empty.")
                continue

            net_pay = input("Enter Net Pay: ")
            if not net_pay:
                print("Error! This entry cannot be empty.")
                continue

            Employee(employee_id, employee_name, hourly_rate, hours_worked, loans, deductions, net_pay)

        except ValueError as e:
            print(f"Value Error: {e}")

get_employee_data()