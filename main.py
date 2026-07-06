students = []
while True:
    print("\n1. Add student")
    print("2. Show Student")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")
    print("6. Total Student")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter Student Name: ")
        students.append(name)
      
    elif choice == "2":
        for student in students:
            print(student)

    elif choice =="3":
        name = input("Enter Student Name: ")

        if name in students:
            print("Student Found!")
        else:
            print("student Not Found!")
    elif choice =="4":
            name = input("Enter Student Name: ")
            
            if name in students:
                 students.remove(name)
                 print("student Deleted!")
    elif choice =="5":
         break
    
    elif choice == "6":
         print("Total Students", len(student))
         
         

