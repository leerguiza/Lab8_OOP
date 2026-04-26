# ============================================================
#  Exercise 2: Employee Payroll System
# ============================================================

REGULAR_HOURS = 160
OVERTIME_MULTIPLIER = 1.5


def get_employees():
    employees = []

    while True:
        try:
            count = int(input("Enter the number of employees: "))
            if count < 1:
                print("There must be at least one employee.")
            else:
                break
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    for i in range(count):
        print(f"\n--- Employee {i + 1} ---")

        name = input("Enter employee name: ").strip()
        if not name:
            name = f"Employee {i + 1}"
            print(f"No name entered. Using '{name}'.")

        while True:
            try:
                wage = float(input("Enter hourly wage (PHP): "))
                if wage < 0:
                    print("Wage cannot be negative.")
                else:
                    break
            except ValueError:
                print("Invalid input. Please enter a numeric value.")

        while True:
            try:
                hours = float(input("Enter total hours worked: "))
                if hours < 0:
                    print("Hours cannot be negative.")
                else:
                    break
            except ValueError:
                print("Invalid input. Please enter a numeric value.")

        # Salary computation
        if hours <= REGULAR_HOURS:
            base_salary = wage * hours
            overtime_hours = 0
            overtime_pay = 0.0
        else:
            base_salary = wage * REGULAR_HOURS
            overtime_hours = hours - REGULAR_HOURS
            overtime_pay = overtime_hours * wage * OVERTIME_MULTIPLIER

        total_salary = base_salary + overtime_pay

        employees.append({
            "name": name,
            "wage": wage,
            "hours": hours,
            "base_salary": base_salary,
            "overtime_hours": overtime_hours,
            "overtime_pay": overtime_pay,
            "total_salary": total_salary,
        })

    return employees


def display_payroll(employees):
    print("\n" + "=" * 70)
    print("                      PAYROLL REPORT")
    print("=" * 70)
    print("{:<20} {:>8} {:>12} {:>12} {:>12}".format(
        "Name", "Hours", "Base Pay", "Overtime", "Total Pay"))
    print("-" * 70)

    grand_total = 0
    for e in employees:
        overtime_str = f"PHP {e['overtime_pay']:>8.2f}" if e["overtime_hours"] > 0 else "—"
        print("{:<20} {:>8.1f} {:>12.2f} {:>12} {:>12.2f}".format(
            e["name"],
            e["hours"],
            e["base_salary"],
            overtime_str,
            e["total_salary"],
        ))
        if e["overtime_hours"] > 0:
            print(f"  ** Overtime: {e['overtime_hours']:.1f} hrs at 1.5x rate")
        grand_total += e["total_salary"]

    print("-" * 70)
    print(f"{'TOTAL PAYROLL':>50}  PHP {grand_total:>10.2f}")
    print("=" * 70)


def payroll_menu():
    print("\n" + "=" * 40)
    print("     EMPLOYEE PAYROLL SYSTEM")
    print("=" * 40)

    employees = get_employees()
    display_payroll(employees)

    while True:
        print("\n[1] Add more employees")
        print("[2] Display payroll report")
        print("[3] Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            new_emps = get_employees()
            employees.extend(new_emps)
            print(f"{len(new_emps)} employee(s) added.")
        elif choice == "2":
            display_payroll(employees)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-3.")


if __name__ == "__main__":
    payroll_menu()