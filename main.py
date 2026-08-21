import numpy as np


class Student:
    def __init__(self, id, name, marks):
        self.id = id
        self.name = name
        self.__marks = marks

    def get_marks(self):
        print(self.__marks)

    def set_marks(self, marks):
        self.__marks = marks

    def display(self):
        arr= np.array(self.__marks)
        print("Student ID:", self.id)
        print("Student Name:", self.name)
        print("Marks:", self.__marks)


class SMS:
    def __init__(self):
        self.students = [Student(101,"ram", [90, 80, 70]), 
                         Student(102,"shyam", [85, 75, 65]), 
                         Student(103,"hari", [95, 85, 75])
                         ]

    def add_student(self):
        while True:
            try:
                id = int(input("Enter Student ID: "))
                if id > 0:
                    break
                else:
                    print("ID must be greater than 0.")
            except:
                print("Please enter a valid numeric ID.")
        while True:
            name = input("Enter Student Name: ").strip()
            if name != "" and name.replace(" ", "").isalpha():
                break
            else:
                print("Please enter a valid name.")
        marks = []
        subjects = ["psychology", "python", "java"]
    
        while True:
                try:
                    mark = int(input(f"Enter marks for {subjects}: "))
                    if 0 <= mark <= 100:
                        marks.append(mark)
                        break
                    else:
                        print("Marks must be between 0 and 100.")
                except:
                    print("Please enter valid numeric marks.")

        student = Student(id, name, marks)
        self.students.append(student)
        print("Student added successfully.")

    def show_student(self):
        if len(self.students) != 0:
            for student in self.students:
               if student.display():
                   break
        else:
            print("No data found!")

    def remove_student(self):
        if len(self.students) != 0:
            id = int(input("Enter Student ID to remove: "))
            for student in self.students:
                if student.id == id:
                    self.students.remove(student)
                    print("Student removed successfully.")
                    return
            print("Student not found.")
        else:
            print("No data found!")

    def search_student(self):
        while True:
            try:
                id=int(input("enter student id: "))

                for student in self.students:
                    if len(self.students) !=0:
                        student.display()
                        break
                else:
                    print("student not found")
                    break
                break
            except:
                print("Enter valid id")
    def update_student(self):
        if len(self.students) != 0:
            while True:
                try:
                    std_id = int(input("Enter student ID: "))

                    found = False

                    for student in self.students:
                        if student.id == std_id:
                            
                            while True:
                                print("\n1. Update Name")
                                print("2. Update Marks")
                                print("3. Exit")

                                choice = int(input("Enter your choice between 1 to 3: "))

                                if choice == 1:
                                    new_name = input("Enter the new name: ").strip()

                                    if (len(new_name) >= 2 and
                                        len(new_name) <= 50 and
                                        new_name.replace(" ", "").isalpha()):

                                        student.name = new_name
                                        print("Student name updated successfully.")
                                        break
                                    else:
                                        print("enter vaild name")

                                elif choice == 2:
                                    while True:
                                        print("\n1. Update Python Marks")
                                        print("2. Update Java Marks")
                                        print("3. Update C Marks")
                                        print("4. Exit")

                                        ch = int(input(
                                            "Enter your subject choice between 1 to 4: "
                                        ))

                                        if ch == 1:
                                            marks = float(
                                                input("Enter Python marks: ")
                                            )

                                            if 0 <= marks <= 100:
                                                student._Student__marks[0]=marks
                                                print(
                                                    "Python marks updated successfully."
                                                )
                                                break
                                            else:
                                                print(
                                                    "Marks must be between 0 and 100."
                                                )

                                        elif ch == 2:
                                            marks = float(
                                                input("Enter Java marks: ")
                                            )

                                            if 0 <= marks <= 100:
                                                student._Student__marks[1] = marks
                                                print(
                                                    "Java marks updated successfully."
                                                )
                                                break
                                            else:
                                                print(
                                                    "Marks must be between 0 and 100."
                                                )

                                        elif ch == 3:
                                            marks = float(
                                                input("Enter C marks: ")
                                            )

                                            if 0 <= marks <= 100:
                                                student._Student__marks[2] = marks
                                                print(
                                                    "C marks updated successfully."
                                                )
                                                break
                                            else:
                                                print(
                                                    "Marks must be between 0 and 100."
                                                )

                                        elif ch == 4:
                                            print("Exiting subject update menu.")
                                            break

                                        else:
                                            print("Invalid subject choice.")

                                elif choice == 3:
                                    break

                                else:
                                    print("Invalid choice.")

                            break

                    break

                except ValueError:
                    print("Please enter a valid number.")

        else:
            print("No students available.")

obj = SMS()
obj.show_student()
obj.update_student()
