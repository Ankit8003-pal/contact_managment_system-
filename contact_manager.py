# Name: Ankit Kumar
# Date: 20-11
# Project Title: Contact Manager

import csv
import json
from datetime import datetime

print("===========================================")
print("========= K.R. Mangalam University ========")
print("===========================================")
print("******** Contact_Managment_System********")

# ---------------------------------------------------------
# ERROR LOGGING FUNCTION
# ---------------------------------------------------------
def log_error(operation, error_message):
    with open("error_log.txt", "a") as log:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log.write(f"[{timestamp}] Operation: {operation} | Error: {error_message}\n")

# ---------------------------------------------------------
# LOAD CONTACTS FROM CSV
# ---------------------------------------------------------
def load_contacts():
    try:
        with open("contacts.csv", "r") as file:
            reader = csv.DictReader(file)
            return list(reader)
    except FileNotFoundError:
        log_error("Load Contacts", "CSV file not found")
        return []
    except Exception as e:
        log_error("Load Contacts", str(e))
        return []

# ---------------------------------------------------------
# SAVE CONTACTS TO CSV
# ---------------------------------------------------------
def save_contacts(contacts):
    try:
        with open('contacts.csv', 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=["name", "phone", "email"])
            writer.writeheader()
            writer.writerows(contacts)
        print("Contacts saved successfully.")
    except Exception as e:
        log_error("Save Contacts", str(e))
        print(f"Error saving contacts: {e}")

# ---------------------------------------------------------
# CREATE CONTACT
# ---------------------------------------------------------
def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email address: ")
    contact = {"name": name, "phone": phone, "email": email}
    return contact

# ---------------------------------------------------------
# SEARCH CONTACT
# ---------------------------------------------------------
def search_contact(contacts):
    search_name = input("Enter the name to search: ")
    for contact in contacts:
        if contact["name"].lower() == search_name.lower():
            print("Contact Found:")
            print(contact)
            return contact
    print("Contact not found.")
    return None

# ---------------------------------------------------------
# UPDATE CONTACT
# ---------------------------------------------------------
def update_contact(contacts):
    name = input("Enter the name to update: ")
    found = False

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            found = True
            print("1. Update Phone")
            print("2. Update Email")
            choice = input("Enter choice: ")

            if choice == "1":
                contact["phone"] = input("Enter new phone: ")
            elif choice == "2":
                contact["email"] = input("Enter new email: ")
            else:
                print("Invalid choice.")

            save_contacts(contacts)
            export_to_json(contacts)
            print("Contact updated successfully.")
            break

    if not found:
        print("Contact not found.")

# ---------------------------------------------------------
# DELETE CONTACT (NOW REMOVES FROM CSV + JSON)
# ---------------------------------------------------------
def delete_contact(contacts):
    name = input("Enter the name to delete: ")
    updated_list = [c for c in contacts if c["name"].lower() != name.lower()]

    if len(updated_list) == len(contacts):
        print("Contact not found.")
    else:
        print("Contact deleted successfully.")
        contacts[:] = updated_list  
        save_contacts(contacts)
        export_to_json(contacts)   # NEW → also deletes from JSON

# ---------------------------------------------------------
# EXPORT CSV → JSON
# ---------------------------------------------------------
def export_to_json(contacts):
    try:
        with open("contacts.json", "w") as json_file:
            json.dump(contacts, json_file, indent=4)
        print("JSON file updated.")
    except Exception as e:
        log_error("Export to JSON", str(e))

# ---------------------------------------------------------
# LOAD JSON → SHOW CONTACTS
# ---------------------------------------------------------
def load_json():
    try:
        with open("contacts.json", "r") as file:
            contacts = json.load(file)
            print("\nContacts from JSON:")
            for c in contacts:
                print(c)
    except FileNotFoundError:
        log_error("Load JSON", "JSON file not found")
        print("JSON file not found.")
    except json.JSONDecodeError:
        log_error("Load JSON", "JSON is corrupted")
        print("JSON file is corrupted.")
    except Exception as e:
        log_error("Load JSON", str(e))

# ---------------------------------------------------------
# DISPLAY CONTACTS AS TABLE
# ---------------------------------------------------------
def display_contacts():
    try:
        with open("contacts.csv", "r") as file:
            reader = csv.DictReader(file)
            contacts = list(reader)

            if not contacts:
                print("No contacts available.")
                return

            print("\nName\t\tPhone\t\tEmail")
            print("-" * 50)

            for c in contacts:
                print(f"{c['name']:<15}\t{c['phone']:<15}\t{c['email']}")

    except FileNotFoundError:
        log_error("Display Contacts", "CSV file missing")
        print("CSV file not found.")
    except Exception as e:
        log_error("Display Contacts", str(e))
        print("Error displaying contacts:", e)

# ---------------------------------------------------------
# MAIN PROGRAM LOOP
# ---------------------------------------------------------
contacts = load_contacts()

while True:
    print("\n--- Contact Manager Menu ---")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Display All Contacts")
    print("6. Export to JSON")
    print("7. Load from JSON")
    print("8. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        contact = add_contact()
        contacts.append(contact)
        save_contacts(contacts)
        export_to_json(contacts)

    elif choice == "2":
        search_contact(contacts)

    elif choice == "3":
        update_contact(contacts)

    elif choice == "4":
        delete_contact(contacts)

    elif choice == "5":
        display_contacts()

    elif choice == "6":
        export_to_json(contacts)

    elif choice == "7":
        load_json()

    elif choice == "8":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.")
