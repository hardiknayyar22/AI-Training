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
            "projects": {
                "P1": {"hours": 80, "rating": 4.1}
            }
        },
        "E103": {
            "name": "Rahul",
            "skills": ["Python", "Java"],
            "projects": {}
        },
        "E104": {
            "name": "Priya",
            "skills": ["Python", "SQL", "Java"],
            "projects": {
                "P1": {"hours": 40, "rating": 4.3}
            }
        }
    },
    "projects": {
        "P1": {"name": "AI Platform", "budget": 500000},
        "P2": {"name": "Data Migration", "budget": 200000}
    }
}


def add_or_update_employee():
    employee_id = input("Enter employee ID: ")
    employee_name = input("Enter employee name: ")

    employees = organization.get("employees", {})

    if employee_id in employees:
        employees[employee_id]["name"] = employee_name
        print("Employee name updated.")
    else:
        employees[employee_id] = {
            "name": employee_name,
            "skills": [],
            "projects": {}
        }
        print("Employee added successfully.")

    while True:
        skill = input("Enter a skill, or press Enter to finish: ")

        if skill == "":
            break

        if skill not in employees[employee_id]["skills"]:
            employees[employee_id]["skills"].append(skill)
            print("Skill added.")
        else:
            print("This skill is already present.")


def assign_project():
    employee_id = input("Enter employee ID: ")
    project_id = input("Enter project ID: ")

    employees = organization.get("employees", {})
    projects = organization.get("projects", {})

    if employee_id not in employees:
        print("Invalid employee ID.")
        return

    if project_id not in projects:
        print("Invalid project ID.")
        return

    try:
        hours = float(input("Enter hours worked: "))
        rating = float(input("Enter performance rating from 1 to 5: "))

        if hours <= 0:
            print("Hours must be greater than zero.")
        elif rating < 1 or rating > 5:
            print("Rating must be between 1 and 5.")
        else:
            employees[employee_id]["projects"][project_id] = {
                "hours": hours,
                "rating": rating
            }
            print("Project assigned or updated successfully.")
    except ValueError:
        print("Please enter valid numbers for hours and rating.")


def calculate_performance_score(employee_id):
    employees = organization.get("employees", {})

    if employee_id not in employees:
        return None

    employee_projects = employees[employee_id].get("projects", {})
    total_hours = 0
    total_score = 0

    for project_id, project_details in employee_projects.items():
        hours = project_details.get("hours", 0)
        rating = project_details.get("rating", 0)

        total_hours = total_hours + hours
        total_score = total_score + (hours * rating)

    if total_hours == 0:
        return None

    performance_score = total_score / total_hours
    return performance_score


def show_employee_score():
    employee_id = input("Enter employee ID: ")
    employees = organization.get("employees", {})

    if employee_id not in employees:
        print("Invalid employee ID.")
    else:
        score = calculate_performance_score(employee_id)

        if score is None:
            print("This employee is not working on any project.")
        else:
            print("Performance score:", round(score, 2))


def find_top_performer():
    employees = organization.get("employees", {})
    employee_scores = {
        employee_id: calculate_performance_score(employee_id)
        for employee_id in employees
    }

    top_employee_id = None
    highest_score = -1

    for employee_id, score in employee_scores.items():
        if score is not None and score > highest_score:
            highest_score = score
            top_employee_id = employee_id

    if top_employee_id is None:
        print("There are no employees with project work.")
    else:
        employee_name = employees[top_employee_id].get("name", "Unknown")
        print("Top Performer:", top_employee_id)
        print("Name:", employee_name)
        print("Score:", round(highest_score, 2))


def search_employees_by_skills():
    required_skills = []
    number_of_skills = input("How many skills do you want to search for? ")

    try:
        number_of_skills = int(number_of_skills)

        if number_of_skills <= 0:
            print("Enter at least one skill.")
            return

        for number in range(number_of_skills):
            skill = input("Enter required skill: ")

            if skill not in required_skills:
                required_skills.append(skill)

        employees = organization.get("employees", {})
        found_employee = False

        for employee_id, employee_details in employees.items():
            employee_skills = employee_details.get("skills", [])
            employee_projects = employee_details.get("projects", {})

            has_all_skills = True

            for skill in required_skills:
                if skill not in employee_skills:
                    has_all_skills = False

            if has_all_skills and len(employee_projects) > 0:
                print(employee_id, employee_details.get("name", "Unknown"))
                found_employee = True

        if found_employee == False:
            print("No employees found with all these skills and an active project.")

    except ValueError:
        print("Please enter a valid whole number.")


def show_project_report():
    projects = organization.get("projects", {})
    employees = organization.get("employees", {})

    for project_id, project_details in projects.items():
        total_hours = 0
        total_rating = 0
        employee_count = 0

        for employee_id, employee_details in employees.items():
            employee_projects = employee_details.get("projects", {})

            if project_id in employee_projects:
                project_work = employee_projects[project_id]
                hours = project_work.get("hours", 0)
                rating = project_work.get("rating", 0)

                total_hours = total_hours + hours
                total_rating = total_rating + rating
                employee_count = employee_count + 1

        if employee_count > 0:
            average_rating = total_rating / employee_count
        else:
            average_rating = 0

        project_name = project_details.get("name", "Unknown")

        print("\nProject ID:", project_id)
        print("Project Name:", project_name)
        print("Total Hours:", total_hours)
        print("Number of Employees:", employee_count)
        print("Average Rating:", round(average_rating, 2))


while True:
    print("\nENTERPRISE RESOURCE ALLOCATION AND PERFORMANCE TRACKER")
    print("1. Add or Update Employee")
    print("2. Assign Project to Employee")
    print("3. Calculate Employee Performance Score")
    print("4. Find Top Performer")
    print("5. Search Employees by Skills")
    print("6. Show Project Utilization Report")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_or_update_employee()
    elif choice == "2":
        assign_project()
    elif choice == "3":
        show_employee_score()
    elif choice == "4":
        find_top_performer()
    elif choice == "5":
        search_employees_by_skills()
    elif choice == "6":
        show_project_report()
    elif choice == "7":
        print("Program ended.")
        break
    else:
        print("Invalid choice. Please select a number from 1 to 7.")
