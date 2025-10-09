print ('Welcome to the Grade Registry Program')

students = []

while True:
    choice =input ("Would you like to add a new student Y/N\n")
 
    if choice == "Y":
        name = input ("Enter the student name:\n")
        print("Enter student GPA for each subject. Enter -1 to stop")
       
        total = 0
        count = 0
 
        while True:
            gpa = float(input())
            if gpa == -1:
                break
            total = total + gpa
            count = count + 1
        if count > 0:
            avg = total / count
            print(avg)
        else:
            avg = 0
        student = avg
        print(name,"average GPA is", avg)

        students.append([name, avg])

    elif choice == "N":
        break
    else:
        print("Invalid please put Y or N")

print("\nThis is the list of students in the system and their corresponding accumilative GPA")
for student in students:
    print(student[0], student[1])