from registration.models import CourseRegistration

records = [
    ("Arun Kumar", "DEMO001", "Python Programming", "CSE", 1),
    ("Priya", "DEMO002", "Web Development", "CSE", 1),
    ("Karthik", "DEMO003", "Digital Electronics", "ECE", 1),
    ("Sneha", "DEMO004", "Data Structures", "CSE", 2),
    ("Vijay", "DEMO005", "Database Management", "IT", 2),
    ("Divya", "DEMO006", "Computer Networks", "CSE", 3),
    ("Rahul", "DEMO007", "Artificial Intelligence", "AIML", 3),
    ("Meena", "DEMO008", "Cyber Security", "CSE", 2),
    ("Surya", "DEMO009", "Machine Learning", "AIML", 3),
    ("Anitha", "DEMO010", "Cloud Computing", "IT", 4)
]

for name, reg, course, dept, sem in records:
    CourseRegistration.objects.update_or_create(
        register_number=reg,
        defaults={
            "student_name": name,
            "course_name": course,
            "department": dept,
            "semester": sem,
            "email": reg.lower() + "@example.com"
        }
    )

print("Total records:", CourseRegistration.objects.count())
