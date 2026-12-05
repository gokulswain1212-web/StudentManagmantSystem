def registration():
    print("Welcome to the Student Registration System!")
    name = input("Enter your name: ")
    age = input("Enter your age: ")
    student_id = input("Enter your student ID: ")

    # Here you can add code to save the student information to a database or file
    print(f"Student {name} (ID: {student_id}, Age: {age}) has been registered successfully.")