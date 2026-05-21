import crud

while True:
    print("1. Створити студента")
    print("2. Створити курс")
    print("3. Отримати всіх студентів")
    print("4. Отримати всі курси")
    print("5. Записати студента на курс")
    print("6. Отримати всіх студентів, які записані на певний курс")
    print("7. Вийти")

    choice = input("Виберіть дію: ")
    if choice == "1":
        name = input("Введіть ім'я студента: ")
        age = input("Введіть вік студента: ")
        major = input("Введіть спеціальність студента: ")
        crud.create_student(name, age, major)
        print("Студент створений успішно!")
        
    elif choice == "2":
        name = input("Введіть назву курсу: ")
        instructor = input("Введіть ім'я викладача: ")
        crud.create_course(name, instructor)
        print("Курс створений успішно!")

    elif choice == "3":
        students = crud.get_students()
        print("Список студентів:")
        for student in students:
            print(f"ID: {student[0]}, Ім'я: {student[1]}, Вік: {student[2]}, Спеціальність: {student[3]}")
            
    elif choice == "4":
        courses = crud.get_courses()
        print("Список курсів:")
        for course in courses:
            print(f"ID: {course[0]}, Назва: {course[1]}, Викладач: {course[2]}")     