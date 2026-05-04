import json
import os
from utils import get_input, confirm_action, print_line

FILE = "data.json"


def load_data():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)


def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


def generate_id(data):
    return str(len(data) + 1)


def add_student():
    data = load_data()
    print_line()
    print("➕ Add New Student")

    student = {
        "id": generate_id(data),
        "name": get_input("Name: "),
        "age": get_input("Age: "),
        "course": get_input("Course: ")
    }

    data.append(student)
    save_data(data)
    print("✅ Student added successfully!")


def view_students():
    data = load_data()
    print_line()

    if not data:
        print("No students found.")
        return

    print("📋 Student List:")
    for s in data:
        print(f"[{s['id']}] {s['name']} | Age: {s['age']} | Course: {s['course']}")


def search_student():
    data = load_data()
    keyword = get_input("Enter name or ID: ").lower()

    results = [s for s in data if keyword in s["name"].lower() or keyword == s["id"]]

    print_line()
    if results:
        print("🔍 Search Results:")
        for s in results:
            print(f"[{s['id']}] {s['name']} | Age: {s['age']} | Course: {s['course']}")
    else:
        print("❌ No match found!")


def update_student():
    data = load_data()
    sid = get_input("Enter Student ID to update: ")

    for s in data:
        if s["id"] == sid:
            print("Leave blank to keep old value")

            name = get_input(f"Name ({s['name']}): ", False)
            age = get_input(f"Age ({s['age']}): ", False)
            course = get_input(f"Course ({s['course']}): ", False)

            if name:
                s["name"] = name
            if age:
                s["age"] = age
            if course:
                s["course"] = course

            save_data(data)
            print("✅ Updated successfully!")
            return

    print("❌ Student not found!")


def delete_student():
    data = load_data()
    sid = get_input("Enter Student ID to delete: ")

    for s in data:
        if s["id"] == sid:
            print(f"Found: {s['name']}")
            if confirm_action("Are you sure you want to delete?"):
                data.remove(s)
                save_data(data)
                print("🗑 Deleted successfully!")
            else:
                print("Cancelled.")
            return

    print("❌ Student not found!")