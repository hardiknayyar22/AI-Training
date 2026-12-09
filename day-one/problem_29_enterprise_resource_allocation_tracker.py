organization = {
    "employees": {
        "E101": {
            "name": "Amit",
            "skills": ["Python", "SQL"],
            "projects": {
                "P1": {"hours": 120, "rating": 4.5},
                "P2": {"hours": 60, "rating": 4.0}
            }
        },
        "E102": {
            "name": "Neha",
            "skills": ["Java", "SQL"],
            "projects": {"P1": {"hours": 80, "rating": 4.1}}
        },
        "E103": {
            "name": "Rahul",
            "skills": ["Python", "Java"],
            "projects": {}
        },
        "E104": {
            "name": "Priya",
            "skills": ["Python", "SQL", "Java"],
            "projects": {"P1": {"hours": 40, "rating": 4.3}}
        }
    },
    "projects": {
        "P1": {"name": "AI Platform", "budget": 500000},
        "P2": {"name": "Data Migration", "budget": 200000}
    }
}


def add_employee():
    employee_id = input("Enter employee ID: ")
    employee_name = input("Enter employee name: ")
    employees = organization.get("employees", {})

    if employee_id not in employees:
        employees[employee_id] = {
            "name": employee_name,
            "skills": [],
            "projects": {}
        }
        print("Employee added.")
    else:
        employees[employee_id]["name"] = employee_name
        print("Employee updated.")

    while True:
        skill = input("Enter skill or press Enter to stop: ")

        if skill == "":
            break

        if skill not in employees[employee_id]["skills"]:
            employees[employee_id]["skills"].append(skill)
            print("Skill added.")
        else:
            print("Skill already exists.")


def assign_project():
    employee_id = input("Enter employee ID: ")
    project_id = input("Enter project ID: ")

    employees = organization.get("employees", {})
    projects = organization.get("projects", {})

    if employee_id not in employees or project_id not in projects:
        print("Invalid employee ID or project ID.")
        return

    try:
        hours = float(input("Enter hours: "))
        rating = float(input("Enter rating from 1 to 5: "))

        if hours <= 0 or rating < 1 or rating > 5:
            print("Enter valid hours and rating.")
        else:
            employees[employee_id]["projects"][project_id] = {
                "hours": hours,
                "rating": rating
            }
            print("Project assigned or updated.")

    except ValueError:
        print("Please enter numbers only.")


def calculate_score(employee_id):
    employees = organization.get("employees", {})
    employee = employees.get(employee_id)

    if employee is None:
        return None

    total_hours = 0
    total_score = 0

    for project_id, details in employee.get("projects", {}).items():
        hours = details.get("hours", 0)
        rating = details.get("rating", 0)

        total_hours = total_hours + hours
        total_score = total_score + (hours * rating)

    if total_hours == 0:
        return None

    return total_score / total_hours


def show_score():
    employee_id = input("Enter employee ID: ")
    employees = organization.get("employees", {})

    if employee_id not in employees:
        print("Employee not found.")
    else:
        score = calculate_score(employee_id)

        if score is None:
            print("Employee has no project.")
        else:
            print("Performance Score:", round(score, 2))


def find_top_performer():
    employees = organization.get("employees", {})

    scores = {
        employee_id: calculate_score(employee_id)
        for employee_id in employees
    }

    top_id = None
    highest_score = -1

    for employee_id, score in scores.items():
        if score is not None and score > highest_score:
            highest_score = score
            top_id = employee_id

    if top_id is None:
        print("No employee has a project.")
    else:
        print("Top Performer:", top_id)
        print("Name:", employees[top_id].get("name"))
        print("Score:", round(highest_score, 2))


def search_by_skills():
    try:
        number = int(input("How many skills do you want to search? "))

        if number <= 0:
            print("Enter a valid number.")
            return

        required_skills = []

        for i in range(number):
            skill = input("Enter skill: ")

            if skill not in required_skills:
                required_skills.append(skill)

        employees = organization.get("employees", {})
        found = False

        for employee_id, employee in employees.items():
            skills = employee.get("skills", [])
            projects = employee.get("projects", {})
            has_all_skills = True

            for skill in required_skills:
                if skill not in skills:
                    has_all_skills = False

            if has_all_skills and len(projects) > 0:
                print(employee_id, employee.get("name"))
                found = True

        if found == False:
            print("No matching employees found.")

    except ValueError:
        print("Please enter a valid number.")


def project_report():
    employees = organization.get("employees", {})
    projects = organization.get("projects", {})

    for project_id, project in projects.items():
        total_hours = 0
        total_rating = 0
        employee_count = 0

        for employee in employees.values():
            employee_projects = employee.get("projects", {})

            if project_id in employee_projects:
                details = employee_projects[project_id]
                total_hours = total_hours + details.get("hours", 0)
                total_rating = total_rating + details.get("rating", 0)
                employee_count = employee_count + 1

        if employee_count > 0:
            average_rating = total_rating / employee_count
        else:
            average_rating = 0

        print("\nProject:", project.get("name"))
        print("Total Hours:", total_hours)
        print("Employees:", employee_count)
        print("Average Rating:", round(average_rating, 2))


while True:
    print("\n1. Add or Update Employee")
    print("2. Assign Project")
    print("3. Calculate Performance Score")
    print("4. Find Top Performer")
    print("5. Search Employees by Skills")
    print("6. Project Utilization Report")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        assign_project()
    elif choice == "3":
        show_score()
    elif choice == "4":
        find_top_performer()
    elif choice == "5":
        search_by_skills()
    elif choice == "6":
        project_report()
    elif choice == "7":
        print("Program ended.")
        break
    else:
        print("Invalid choice.")
