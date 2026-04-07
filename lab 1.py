char = input("Enter the student name: ")
match char:
    case "nihal":
        print("The student name is nihal")
        dob = "25.08.2007"
        reg_no = 12345
        branch = "btech"
        print(f"the date of birth is {dob}")
        print(f" the branch  is {branch}")
        marks1 = int(input("Enter the marks of subject 1: ")) 
        marks2 = int(input("Enter the marks of second subject: "))
        marks3 = int(input("Enter the marks of third subject: "))
        marks4 = int(input("Enter the marks of fourth subject: "))
        marks5 = int(input("Enter the marks of fifth subject: "))
        total_marks = marks1 + marks2 + marks3 + marks4 + marks5
        percentage = (total_marks / 500) * 100
        print(f"The total marks of {char} is {total_marks}")
        print(f"The percentage of {char} is {percentage}%")
        if percentage >= 50:
            print("pass")
        else:
            print("fail")
    case "sahil": 
        print("The student name is sahil")
        dob = "05.07.2007"
        reg_no = 78954
        branch = "btech"
        print(f"the date of birth is {dob}")
        print(f" the branch  is {branch}")
        marks1 = int(input("Enter the marks of subject 1: ")) 
        marks2 = int(input("Enter the marks of second subject: "))
        marks3 = int(input("Enter the marks of third subject: "))
        marks4 = int(input("Enter the marks of fourth subject: "))
        marks5 = int(input("Enter the marks of fifth subject: "))
        total_marks = marks1 + marks2 + marks3 + marks4 + marks5
        percentage = (total_marks / 500) * 100
        print(f"The total marks of {char} is {total_marks}")
        print(f"The percentage of {char} is {percentage}%")
        if percentage >= 50:
            print("pass")
        else:
            print("fail")
    case "satyarth":
        print("The student name is satyarth")
        dob = "14.01.2007"
        reg_no = 12548
        branch = "btech"
        print(f"the date of birth is {dob}")
        print(f" the branch  is {branch}")
        marks1 = int(input("Enter the marks of subject 1: ")) 
        marks2 = int(input("Enter the marks of second subject: "))
        marks3 = int(input("Enter the marks of third subject: "))
        marks4 = int(input("Enter the marks of fourth subject: "))
        marks5 = int(input("Enter the marks of fifth subject: "))
        total_marks = marks1 + marks2 + marks3 + marks4 + marks5
        percentage = (total_marks / 500) * 100
        print(f"The total marks of {char} is {total_marks}")
        print(f"The percentage of {char} is {percentage}%")       
        if percentage >= 50:
            print("pass")
        else:
            print("fail")
    case _:
        print("Invalid student name")