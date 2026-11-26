import json 
from abc import ABC, abstractmethod
from pathlib import Path

database = "school_data.json"
data = {"students": [], "teachers": []}

if Path(database).exists():
    with open(database, "r") as f:
        content = f.read()
        if content:
            data = json.loads(content)

def save():
    with open(database, "w") as f:
        json.dump(data, f, indent=4)

class Person(ABC):
    @abstractmethod
    def get_roles(self):
        pass

    @abstractmethod
    def register(self):
        pass 

    @abstractmethod
    def show_details(self):
        pass
    
    @staticmethod
    def validate_email(email):
        if "@" in email and "." in email:
            return True 
        else:
            return False 

class Student(Person):
    def get_roles(self):
        return "Student"
    
    def register(self):
        name = input("Enter student name: ")
        email = input("Enter student email: ")
        age = input("Enter student age: ")
        roll_no = input("Enter student roll number: ")
        if not Person.validate_email(email):
            print("Invalid email format.")
            return
        for i in data["students"]:
            if i["roll_no"] == roll_no:
                print("Student with this roll number already exists.")
                return
        data['students'].append({
            "name": name,
            "email": email,
            "age": age,
            "roll_no": roll_no,
            "grades": {}
        })
        save()
        print(f"Student {name} registered successfully.")
        
    def show_details(self):
        roll_no = input("Enter student roll number: ")
        for i in data["students"]:
            if i["roll_no"] == roll_no:
                grades = i.get("grades", {})
                avg_grade = sum(grades.values()) / len(grades) if grades else 0
                print(f"Name: {i['name']}, Email: {i['email']}, grades: {grades}, Average Grade: {avg_grade:.1f}")
                return 

    def add_grade(self):
        roll_no = input("Enter student roll number: ")
        for i in data["students"]:
            if i["roll_no"] == roll_no:
                subject = input("Enter subject name: ")
                grade = float(input("Enter grade: "))
                i.setdefault("grades", {})[subject] = grade
                save()
                print(f"Grade added for {i['name']}.")
                return 
        print("Student not found.")

class Teacher(Person):
    def get_roles(self):
        return "Teacher"
    
    def register(self):
        name = input("tell your name :- ")
        age = int(input("tell your age :- "))
        email = input("tell your mail :- ")
        subject = input("subject : ")
        emp_id = input("tell your emp_id number :- ")

        if not Person.validate_email(email):
            print("invalid Email ")
            return

        for i in data['teachers']:
            if i['emp_id'] == emp_id:
                print("Teacher already exist")
                return 
        
        data['teachers'].append({
            "name" : name, 
            "age" : age,
            "email" : email,
            "subject" : subject,
            "emp_id":emp_id,
        })
        save()
        print(f"Teacher {name} registerd")

    def show_details(self):
        emp_id = input("Employee ID: ")

        for t in data["teachers"]:
            if t["emp_id"] == emp_id:
                print(f"\n  Name    : {t['name']}")
                print(f"  Subject : {t['subject']}")
                print(f"  Emp ID  : {t['emp_id']}")
                return
        print("Teacher not found.")

        

stud = Student()
tech = Teacher()
print("press 1  to register a student")
print("press 2  to register a teacher")
print("press 3  to add grades")
print("press 4  to show a student detail")
print("press 5  to show a teacher detail")


choice = int(input("please tell your choice :- "))

if choice == 1:
    stud.register()

elif choice == 2:
    tech.register()

elif choice == 3:
    stud.add_grade()

elif choice == 4:
    stud.show_details()

elif choice == 5:
    tech.show_details()