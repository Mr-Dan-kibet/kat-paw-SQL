from datetime import datetime
from lib.helpers import print_header, display_table
from lib.models.breeds import Breed
from lib.models.cats import Cat
from lib.models.owners import Owner
from lib.models.adoptions import Adoption
from lib.main import Session


#           MAIN MENU

def main_menu():
    """Main application menu."""
    while True:
        print_header("KATPAW MANAGEMENT SYSTEM")

        print("1. Manage Breeds")
        print("2. Manage Cats")
        print("3. Manage Owners")
        print("4. Manage Adoptions")
        print("5. Exit")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            breeds_menu()
        elif choice == "2":
            cats_menu()
        elif choice == "3":
            owners_menu()
        elif choice == "4":
            adoptions_menu()
        elif choice == "5":
            print("\nExiting... Goodbye!\n")
            break
        else:
            print("Invalid choice. Try again.\n")



#           BREEDS MENU

def breeds_menu():
    """Breeds management submenu."""
    session = Session()
    
    while True:
        print_header("BREEDS MENU")

        print("1. View All Breeds")
        print("2. Add Breed")
        print("3. Update Breed")
        print("4. Delete Breed")
        print("5. Search Breed by Name")
        print("6. Back to Main Menu")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            breeds = Breed.get_all(session)
            if breeds:
                rows = [[b.id, b.name] for b in breeds]
                display_table(rows, ["ID", "Name"])
            else:
                print("No breeds found.\n")

        elif choice == "2":
            name = input("Enter new breed name: ").strip()
            if name:
                breed = Breed.create(session, name)
                if breed:
                    print(f"Breed '{name}' added successfully!\n")
            else:
                print("Breed name cannot be empty.\n")

        elif choice == "3":
            breed_id = input("Enter Breed ID to update: ").strip()
            if breed_id.isdigit():
                new_name = input("Enter new name: ").strip()
                if new_name:
                    result = Breed.update(session, int(breed_id), new_name)
                    if result:
                        print(f"Breed updated successfully!\n")
                    else:
                        print(f"Breed with ID {breed_id} not found.\n")
                else:
                    print("Name cannot be empty.\n")
            else:
                print("Invalid ID.\n")

        elif choice == "4":
            breed_id = input("Enter Breed ID to delete: ").strip()
            if breed_id.isdigit():
                if Breed.delete(session, int(breed_id)):
                    print("Breed deleted successfully!\n")
                else:
                    print(f"Breed with ID {breed_id} not found.\n")
            else:
                print("Invalid ID.\n")

        elif choice == "5":
            name = input("Enter name to search: ").strip()
            results = Breed.find_by_name(session, name)
            if results:
                rows = [[b.id, b.name] for b in results]
                display_table(rows, ["ID", "Name"])
            else:
                print("No matching breeds found.\n")

        elif choice == "6":
            session.close()
            break
        else:
            print("Invalid choice. Try again.\n")



#           CATS MENU

def cats_menu():
    """Cats management submenu."""
    session = Session()
    
    while True:
        print_header("CATS MENU")

        print("1. View All Cats")
        print("2. Add Cat")
        print("3. Update Cat")
        print("4. Delete Cat")
        print("5. Search Cat by Name")
        print("6. Search Cat by Gender")
        print("7. Search Cat by Breed")
        print("8. Back to Main Menu")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            cats = Cat.get_all(session)
            if cats:
                rows = [
                    [c.id, c.cat_name, c.gender, c.date_of_birth, c.breed_id]
                    for c in cats
                ]
                display_table(rows, ["ID", "Name", "Gender", "DOB", "Breed ID"])
            else:
                print("No cats found.\n")

        elif choice == "2":
            name = input("Cat name: ").strip()
            gender = input("Gender (Male/Female): ").strip()
            dob_str = input("Date of birth (YYYY-MM-DD) or press Enter to skip: ").strip()
            breed_id = input("Breed ID: ").strip()

            if name and gender and breed_id.isdigit():
                try:
                    dob = datetime.strptime(dob_str, "%Y-%m-%d").date() if dob_str else None
                    cat = Cat.create(session, name, gender, dob, int(breed_id))
                    if cat:
                        print(f"Cat '{name}' added successfully!\n")
                except ValueError:
                    print("Invalid date format. Use YYYY-MM-DD.\n")
            else:
                print("Please provide valid inputs.\n")

        elif choice == "3":
            cat_id = input("Enter Cat ID to update: ").strip()
            if cat_id.isdigit():
                print("Leave blank to keep current value:")
                name = input("New name: ").strip() or None
                gender = input("New gender: ").strip() or None
                dob_str = input("New date of birth (YYYY-MM-DD): ").strip()
                breed_id = input("New breed ID: ").strip()

                try:
                    dob = datetime.strptime(dob_str, "%Y-%m-%d").date() if dob_str else None
                    breed_id = int(breed_id) if breed_id else None
                    
                    result = Cat.update(session, int(cat_id), name, gender, dob, breed_id)
                    if result:
                        print("Cat updated successfully!\n")
                    else:
                        print(f"Cat with ID {cat_id} not found.\n")
                except ValueError:
                    print("Invalid input format.\n")
            else:
                print("Invalid ID.\n")

        elif choice == "4":
            cat_id = input("Enter Cat ID to delete: ").strip()
            if cat_id.isdigit():
                if Cat.delete(session, int(cat_id)):
                    print("Cat deleted successfully!\n")
                else:
                    print(f"Cat with ID {cat_id} not found.\n")
            else:
                print("Invalid ID.\n")

        elif choice == "5":
            name = input("Enter name to search: ").strip()
            results = Cat.find_by_name(session, name)
            if results:
                rows = [
                    [c.id, c.cat_name, c.gender, c.date_of_birth, c.breed_id]
                    for c in results
                ]
                display_table(rows, ["ID", "Name", "Gender", "DOB", "Breed ID"])
            else:
                print("No matching cats found.\n")

        elif choice == "6":
            gender = input("Enter gender (Male/Female): ").strip()
            results = Cat.find_by_gender(session, gender)
            if results:
                rows = [
                    [c.id, c.cat_name, c.gender, c.date_of_birth, c.breed_id]
                    for c in results
                ]
                display_table(rows, ["ID", "Name", "Gender", "DOB", "Breed ID"])
            else:
                print(f"No {gender} cats found.\n")

        elif choice == "7":
            breed_id = input("Enter breed ID: ").strip()
            if breed_id.isdigit():
                results = Cat.find_by_breed(session, int(breed_id))
                if results:
                    rows = [
                        [c.id, c.cat_name, c.gender, c.date_of_birth, c.breed_id]
                        for c in results
                    ]
                    display_table(rows, ["ID", "Name", "Gender", "DOB", "Breed ID"])
                else:
                    print(f"No cats found for breed ID {breed_id}.\n")
            else:
                print("Invalid breed ID.\n")

        elif choice == "8":
            session.close()
            break
        else:
            print("Invalid choice. Try again.\n")



#           OWNERS MENU

def owners_menu():
    """Owners management submenu."""
    session = Session()
    
    while True:
        print_header("OWNERS MENU")

        print("1. View All Owners")
        print("2. Add Owner")
        print("3. Update Owner")
        print("4. Delete Owner")
        print("5. Search Owner by Name")
        print("6. Search Owner by Residence")
        print("7. Back to Main Menu")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            owners = Owner.get_all(session)
            if owners:
                rows = [
                    [o.id, o.owner_name, o.date_of_birth, o.family_type, o.family_size, o.residence]
                    for o in owners
                ]
                display_table(rows, ["ID", "Name", "DOB", "Family Type", "Family Size", "Residence"])
            else:
                print("No owners found.\n")

        elif choice == "2":
            name = input("Owner name: ").strip()
            dob_str = input("Date of birth (YYYY-MM-DD) or press Enter to skip: ").strip()
            family_type = input("Family type (Single/Couple/Family): ").strip()
            family_size = input("Family size: ").strip()
            residence = input("Residence: ").strip()

            if name and family_type and family_size.isdigit() and residence:
                try:
                    dob = datetime.strptime(dob_str, "%Y-%m-%d").date() if dob_str else None
                    owner = Owner.create(session, name, dob, family_type, int(family_size), residence)
                    if owner:
                        print(f"Owner '{name}' added successfully!\n")
                except ValueError:
                    print("Invalid date format. Use YYYY-MM-DD.\n")
            else:
                print("Please provide valid inputs.\n")

        elif choice == "3":
            owner_id = input("Enter Owner ID to update: ").strip()
            if owner_id.isdigit():
                print("Leave blank to keep current value:")
                name = input("New name: ").strip() or None
                dob_str = input("New date of birth (YYYY-MM-DD): ").strip()
                family_type = input("New family type: ").strip() or None
                family_size = input("New family size: ").strip()
                residence = input("New residence: ").strip() or None

                try:
                    dob = datetime.strptime(dob_str, "%Y-%m-%d").date() if dob_str else None
                    family_size = int(family_size) if family_size else None
                    
                    result = Owner.update(session, int(owner_id), name, dob, family_type, family_size, residence)
                    if result:
                        print("Owner updated successfully!\n")
                    else:
                        print(f"Owner with ID {owner_id} not found.\n")
                except ValueError:
                    print("Invalid input format.\n")
            else:
                print("Invalid ID.\n")

        elif choice == "4":
            owner_id = input("Enter Owner ID to delete: ").strip()
            if owner_id.isdigit():
                if Owner.delete(session, int(owner_id)):
                    print("Owner deleted successfully!\n")
                else:
                    print(f"Owner with ID {owner_id} not found.\n")
            else:
                print("Invalid ID.\n")

        elif choice == "5":
            name = input("Enter name to search: ").strip()
            results = Owner.find_by_name(session, name)
            if results:
                rows = [
                    [o.id, o.owner_name, o.date_of_birth, o.family_type, o.family_size, o.residence]
                    for o in results
                ]
                display_table(rows, ["ID", "Name", "DOB", "Family Type", "Family Size", "Residence"])
            else:
                print("No owners found.\n")

        elif choice == "6":
            residence = input("Enter residence to search: ").strip()
            results = Owner.find_by_residence(session, residence)
            if results:
                rows = [
                    [o.id, o.owner_name, o.date_of_birth, o.family_type, o.family_size, o.residence]
                    for o in results
                ]
                display_table(rows, ["ID", "Name", "DOB", "Family Type", "Family Size", "Residence"])
            else:
                print(f"No owners found in '{residence}'.\n")

        elif choice == "7":
            session.close()
            break
        else:
            print("Invalid choice. Try again.\n")



#         ADOPTIONS MENU

def adoptions_menu():
    """Adoptions management submenu."""
    session = Session()
    
    while True:
        print_header("ADOPTIONS MENU")

        print("1. View All Adoptions")
        print("2. Add Adoption")
        print("3. Update Adoption")
        print("4. Delete Adoption")
        print("5. View Adoptions by Owner")
        print("6. View Adoptions by Cat")
        print("7. Search by Status")
        print("8. Back to Main Menu")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            adoptions = Adoption.get_all(session)
            if adoptions:
                rows = [
                    [a.id, a.cat_id, a.owner_id, a.date_adopted, a.status]
                    for a in adoptions
                ]
                display_table(rows, ["ID", "Cat ID", "Owner ID", "Date Adopted", "Status"])
            else:
                print("No adoptions found.\n")

        elif choice == "2":
            cat_id = input("Cat ID: ").strip()
            owner_id = input("Owner ID: ").strip()
            date_str = input("Date adopted (YYYY-MM-DD): ").strip()
            status = input("Status (Active/Pending/Completed): ").strip()

            if cat_id.isdigit() and owner_id.isdigit() and date_str and status:
                try:
                    date_adopted = datetime.strptime(date_str, "%Y-%m-%d").date()
                    adoption = Adoption.create(session, int(cat_id), int(owner_id), date_adopted, status)
                    if adoption:
                        print("Adoption recorded successfully!\n")
                except ValueError:
                    print("Invalid date format. Use YYYY-MM-DD.\n")
            else:
                print("Please provide valid inputs.\n")

        elif choice == "3":
            adoption_id = input("Enter Adoption ID to update: ").strip()
            if adoption_id.isdigit():
                print("Leave blank to keep current value:")
                cat_id = input("New cat ID: ").strip()
                owner_id = input("New owner ID: ").strip()
                date_str = input("New date adopted (YYYY-MM-DD): ").strip()
                status = input("New status: ").strip() or None

                try:
                    cat_id = int(cat_id) if cat_id else None
                    owner_id = int(owner_id) if owner_id else None
                    date_adopted = datetime.strptime(date_str, "%Y-%m-%d").date() if date_str else None
                    
                    result = Adoption.update(session, int(adoption_id), cat_id, owner_id, date_adopted, status)
                    if result:
                        print("Adoption updated successfully!\n")
                    else:
                        print(f"Adoption with ID {adoption_id} not found.\n")
                except ValueError:
                    print("Invalid input format.\n")
            else:
                print("Invalid ID.\n")

        elif choice == "4":
            adoption_id = input("Enter Adoption ID to delete: ").strip()
            if adoption_id.isdigit():
                if Adoption.delete(session, int(adoption_id)):
                    print("Adoption deleted successfully!\n")
                else:
                    print(f"Adoption with ID {adoption_id} not found.\n")
            else:
                print("Invalid ID.\n")

        elif choice == "5":
            owner_id = input("Enter Owner ID: ").strip()
            if owner_id.isdigit():
                results = Adoption.list_by_owner(session, int(owner_id))
                if results:
                    rows = [
                        [a.id, a.cat_id, a.owner_id, a.date_adopted, a.status]
                        for a in results
                    ]
                    display_table(rows, ["ID", "Cat ID", "Owner ID", "Date Adopted", "Status"])
                else:
                    print(f"No adoptions found for owner ID {owner_id}.\n")
            else:
                print("Invalid owner ID.\n")

        elif choice == "6":
            cat_id = input("Enter Cat ID: ").strip()
            if cat_id.isdigit():
                results = Adoption.list_by_cat(session, int(cat_id))
                if results:
                    rows = [
                        [a.id, a.cat_id, a.owner_id, a.date_adopted, a.status]
                        for a in results
                    ]
                    display_table(rows, ["ID", "Cat ID", "Owner ID", "Date Adopted", "Status"])
                else:
                    print(f"No adoptions found for cat ID {cat_id}.\n")
            else:
                print("Invalid cat ID.\n")

        elif choice == "7":
            status = input("Enter status to search: ").strip()
            results = Adoption.find_by_status(session, status)
            if results:
                rows = [
                    [a.id, a.cat_id, a.owner_id, a.date_adopted, a.status]
                    for a in results
                ]
                display_table(rows, ["ID", "Cat ID", "Owner ID", "Date Adopted", "Status"])
            else:
                print(f"No adoptions found with status '{status}'.\n")

        elif choice == "8":
            session.close()
            break
        else:
            print("Invalid choice. Try again.\n")



#              RUN

if __name__ == "__main__":
    main_menu()