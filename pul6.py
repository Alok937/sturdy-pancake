def student_profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
student_profile(name="Alok", age=20, grade="A")
