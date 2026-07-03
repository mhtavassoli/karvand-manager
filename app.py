import json
import os

# ========== Error management Functions==========

def ensure_data_directory():
    """Create data directory if it doesn't exist."""
    if not os.path.exists("data"):
        os.makedirs("data")
        print("Created 'data' directory.")

def get_valid_score(prompt="Skill Score (0-100): "):
    """Prompt user for a valid score between 0 and 100, re-prompt on invalid input."""
    while True:
        try:
            score = int(input(prompt))
            if 0 <= score <= 100:
                return score
            else:
                print("Score must be between 0 and 100. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def get_valid_id(prompt="Enter Karvand ID: "):
    """Prompt user for a valid integer ID, re-prompt on invalid input."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid ID. Please enter a number.")

# ========== Core Functions ==========

def get_karvand_info():
    """Get karvand information from user input"""
    print("\n=== Register New Karvand ===")
    
    full_name = input("Full Name: ")
    email = input("Email: ")
    city = input("City: ")
    
    degree = input("Education Degree (Diploma/Bachelor/Master/PhD): ")
    field = input("Field of Study: ")
    
    # Get skills information
    skills = []
    while True:
        add_skill = input("Do you want to add a skill? (y/n): ").lower()
        if add_skill != 'y':
            break
        
        skill_name = input("Skill Name: ")
        level = input("Skill Level (beginner/intermediate/advanced): ")
        score = int(input("Skill Score (0-100): "))
        
        skills.append({
            "name": skill_name,
            "level": level,
            "score": score
        })
    
    # Create karvand dictionary
    karvand = {
        "full_name": full_name,
        "email": email,
        "city": city,
        "education": {
            "degree": degree,
            "field": field
        },
        "skills": skills
    }
    
    return karvand

def load_data():
    """Load data from JSON file;
    if file missing or corrupted, create fresh."""
    
    ensure_data_directory()  # Ensure folder exists

    # Initial data structure
    data = {
        "bootcamp": {
            "title": "Karvand Python",
            "year": 2026
        },
        "karvands": []
    }

    file_path = "data/karvands.json"

    # If file exists, load existing data
    if os.path.exists(file_path):
        try:
            # Check if file is empty
            if os.path.getsize(file_path) > 0:
                with open(file_path, "r") as f:
                    data = json.load(f)
                print("Data loaded successfully.")
            else:
                print("File is empty. Creating new data structure.")
                # Save initial data to create a valid file
                with open(file_path, "w") as f:
                    json.dump(data, f, indent=4)
                print("Created new karvands.json with initial structure.")
        except json.JSONDecodeError:
            print("File is corrupted. Recreating with new data structure.")
            # Recreate the file with initial data
            with open(file_path, "w") as f:
                json.dump(data, f, indent=4)
            print("Recreated karvands.json with initial structure.")
    else:
        # File doesn't exist, create it
        with open(file_path, "w") as f:
            json.dump(data, f, indent=4)
        print("Created new karvands.json with initial structure.")
          
    return data

def save_data(data):
    """Save data to JSON file and generate report."""
    # Ensure directory exists (in case it was deleted)
    ensure_data_directory()

    with open("data/karvands.json", "w") as f:
        json.dump(data, f, indent=4)
    
    # Generate report
    
    total_karvands = len(data["karvands"])
    total_skills = sum(len(k["skills"]) for k in data["karvands"])
    
    # Calculating average skill scores
    all_scores = []
    for k in data["karvands"]:
        for skill in k["skills"]:
            all_scores.append(skill["score"])
    average_skill_score = sum(all_scores) / len(all_scores) if all_scores else 0
        
    # Extracting unique cities
    unique_cities = list(set(k["city"] for k in data["karvands"]))
    unique_cities.sort()  # Sorting cities alphabetically
    
    # Extracting Unique Skills (another way like above)
    unique_skills = sorted(set(skill["name"] for k in data["karvands"] for skill in k["skills"]))
        
    report = {
        "total_karvands": total_karvands,
        "bootcamp": data["bootcamp"],
        "total_skills": total_skills,
        "average_skill_score": round(average_skill_score, 2),  # Rounding to 2 decimal places
        "unique_cities": unique_cities,
        "unique_skills": unique_skills
    }
    
    with open("data/report.json", "w") as f:
        json.dump(report, f, indent=4)
        
def add_karvand(data):
    """Add a new karvand"""
    print("\n" + "="*50)
    print("ADD NEW KARVAND")
    print("="*50)
    
    karvand = get_karvand_info()
    
    # Auto-assign ID
    if data["karvands"]:
        new_id = max(k["id"] for k in data["karvands"]) + 1
    else:
        new_id = 1
    
    karvand["id"] = new_id
    data["karvands"].append(karvand)
    save_data(data)
    print(f"\nKarvand with ID {new_id} registered successfully!")
        
def display_all_karvands(data):
    """Display all karvands"""
    print("\n" + "="*50)
    print("ALL KARVANDS")
    print("="*50)
    
    if not data["karvands"]:
        print("No karvands found!")
        return
    
    print(f"\nTotal Karvands: {len(data['karvands'])}")
    print("-"*50)
    
    for k in data["karvands"]:
        print(f"\nID: {k['id']}")
        print(f"Name: {k['full_name']}")
        print(f"Email: {k['email']}")
        print(f"City: {k['city']}")
        print(f"Education: {k['education']['degree']} in {k['education']['field']}")
        print(f"Skills: {len(k['skills'])} skill(s)")
        if k['skills']:
            for skill in k['skills']:
                print(f"   - {skill['name']} ({skill['level']}) - Score: {skill['score']}")
        print("-"*50)

def search_by_id(data):
    """Search for a karvand by ID"""
    print("\n" + "="*50)
    print("SEARCH BY ID")
    print("="*50)
    
    karvand_id = get_valid_id("Enter Karvand ID: ")  # Validated input
        
    for k in data["karvands"]:
        if k["id"] == karvand_id:
            print("\n" + "="*50)
            print(f"Karvand Found!")
            print("="*50)
            print(f"ID: {k['id']}")
            print(f"Name: {k['full_name']}")
            print(f"Email: {k['email']}")
            print(f"City: {k['city']}")
            print(f"Education: {k['education']['degree']} in {k['education']['field']}")
            print("Skills:")
            if k['skills']:
                for skill in k['skills']:
                    print(f"   - {skill['name']} ({skill['level']}) - Score: {skill['score']}")
            else:
                print("   No skills recorded")
            return
    
    print(f"Karvand with ID {karvand_id} not found!")
    
def search_by_skill(data):
    """Search for karvands by skill"""
    print("\n" + "="*50)
    print("SEARCH BY SKILL")
    print("="*50)
    
    skill_name = input("Enter skill name to search: ").strip().lower()
    if not skill_name:
        print("Skill name cannot be empty.")
        return

    found_karvands = []
    for k in data["karvands"]:
        for skill in k["skills"]:
            if skill["name"].lower() == skill_name:
                found_karvands.append(k)
                break
    
    if found_karvands:
        print(f"\nFound {len(found_karvands)} karvand(s) with skill '{skill_name}':")
        print("-"*50)
        for k in found_karvands:
            print(f"\nID: {k['id']}")
            print(f"Name: {k['full_name']}")
            print(f"City: {k['city']}")
            # Show the skill details
            for skill in k["skills"]:
                if skill["name"].lower() == skill_name:
                    print(f"{skill['name']} ({skill['level']}) - Score: {skill['score']}")
            print("-"*50)
    else:
        print(f"No karvands found with skill '{skill_name}'!")

def edit_karvand(data):
    """Edit a karvand's information"""
    print("\n" + "="*50)
    print("EDIT KARVAND")
    print("="*50)
    
    karvand_id = get_valid_id("Enter Karvand ID to edit: ")
        
    for k in data["karvands"]:
        if k["id"] == karvand_id:
            print(f"\nEditing Karvand: {k['full_name']}")
            print("-"*50)
            
            # Edit fields
            new_name = input(f"Full Name ({k['full_name']}): ").strip()
            if new_name:
                k["full_name"] = new_name
            
            new_email = input(f"Email ({k['email']}): ").strip()
            if new_email:
                k["email"] = new_email
            
            new_city = input(f"City ({k['city']}): ").strip()
            if new_city:
                k["city"] = new_city
            
            new_degree = input(f"Education Degree ({k['education']['degree']}): ").strip()
            if new_degree:
                k["education"]["degree"] = new_degree
            
            new_field = input(f"Field of Study ({k['education']['field']}): ").strip()
            if new_field:
                k["education"]["field"] = new_field
            
            # Edit skills
            edit_skills = input("\nDo you want to edit skills? (y/n): ").lower()
            if edit_skills == 'y':
                print("\nCurrent Skills:")
                if k['skills']:
                    for i, skill in enumerate(k["skills"], 1):
                        print(f"{i}. {skill['name']} ({skill['level']}) - Score: {skill['score']}")
                else:
                    print("   No skills recorded.")
                    
                # Option to add new skill
                add_new = input("\nAdd a new skill? (y/n): ").lower()
                if add_new == 'y':
                    skill_name = input("Skill Name: ").strip()
                    if skill_name:
                        level = input("Skill Level (beginner/intermediate/advanced): ").strip()
                        score = int(input("Skill Score (0-100): "))
                        k["skills"].append({
                            "name": skill_name,
                            "level": level,
                            "score": score
                    })
                    else:
                        print("Skill name cannot be empty.")
            
                save_data(data)
                print(f"\nKarvand with ID {karvand_id} updated successfully!")
                return
        
        print(f"Karvand with ID {karvand_id} not found!")
    
def delete_karvand(data):
    """Delete a karvand by ID"""
    print("\n" + "="*50)
    print("DELETE KARVAND")
    print("="*50)
    
    karvand_id = get_valid_id("Enter Karvand ID to delete: ")
        
    for k in data["karvands"]:
        if k["id"] == karvand_id:
            confirm = input(f"Are you sure you want to delete '{k['full_name']}'? (y/n): ").lower()
            if confirm == 'y':
                data["karvands"].remove(k)
                save_data(data)
                print(f"Karvand with ID {karvand_id} deleted successfully!")
            else:
                print("Deletion cancelled!")
            return
    
    print(f"Karvand with ID {karvand_id} not found!")

def generate_report(data):
    """Generate detailed report"""
    print("\n" + "="*50)
    print("DETAILED REPORT")
    print("="*50)
    
    if not data["karvands"]:
        print("No karvands found!")
        return
    
    print(f"\nBootcamp: {data['bootcamp']['title']}")
    print(f"Year: {data['bootcamp']['year']}")
    print(f"Total Karvands: {len(data['karvands'])}")
    
    # Calculate total skills recorded
    total_skills = sum(len(k["skills"]) for k in data["karvands"])
    print(f"Total Skills Recorded: {total_skills}")

    # City statistics
    cities = {}
    for k in data["karvands"]:
        city = k["city"]
        cities[city] = cities.get(city, 0) + 1
    
    print("\nCities:")
    for city, count in cities.items():
        print(f"   - {city}: {count} karvand(s)")
    
    # Education statistics
    education = {}
    for k in data["karvands"]:
        degree = k["education"]["degree"]
        education[degree] = education.get(degree, 0) + 1
    
    print("\nEducation Levels:")
    for degree, count in education.items():
        print(f"   - {degree}: {count} karvand(s)")
    
    # Skills statistics
    skills = {}
    for k in data["karvands"]:
        for skill in k["skills"]:
            name = skill["name"]
            if name not in skills:
                skills[name] = {"count": 0, "total_score": 0}
            skills[name]["count"] += 1
            skills[name]["total_score"] += skill["score"]
    
    if skills:
        print("\nSkills:")
        for skill_name, stats in skills.items():
            avg_score = stats["total_score"] / stats["count"]
            print(f"   - {skill_name}: {stats['count']} karvand(s), Average Score: {avg_score:.1f}")

def show_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("KARVAND MANAGER")
    print("="*50)
    print("1. Add Karvand")
    print("2. Display All Karvands")
    print("3. Search by ID")
    print("4. Search by Skill")
    print("5. Edit Karvand")
    print("6. Delete Karvand")
    print("7. Detailed Report")
    print("8. Exit")
    print("="*50)

def main():
    """Main program loop"""
    # Load existing data (this will also create folder and file if missing)
    data = load_data()
    
    # Generate initial report (so report.json is always up to date)
    save_data(data)

    print("Welcome to Karvand Manager!")
    print(f"Bootcamp: {data['bootcamp']['title']} - {data['bootcamp']['year']}")
    print(f"Current Karvands: {len(data['karvands'])}")

    while True:
        show_menu()
        choice = input("\nEnter your choice (1-8): ").strip()
        
        if choice == '1':
            add_karvand(data)
        
        elif choice == '2':
            display_all_karvands(data)
        
        elif choice == '3':
            search_by_id(data)
        
        elif choice == '4':
            search_by_skill(data)
        
        elif choice == '5':
            edit_karvand(data)
        
        elif choice == '6':
            delete_karvand(data)
        
        elif choice == '7':
            generate_report(data)
        
        elif choice == '8':
            print("\nGoodbye! Thanks for using Karvand Manager!")
            break
        
        else:
            print("Invalid choice! Please enter a number between 1-8.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
