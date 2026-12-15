
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "learnify.settings")
django.setup()

from academy.models import Course, User

faculty = User.objects.filter(
    email__iexact="krithiga216@gmail.com",
    role="faculty"
).first()

if faculty is None:
    print("Faculty account not found. Check the email and role.")
else:
    courses = [
        ("Python Programming", "Programming"),
        ("Java Programming", "Programming"),
        ("C Programming", "Programming"),
        ("C++ Programming", "Programming"),
        ("Web Development", "Web Development"),
        ("HTML & CSS", "Web Development"),
        ("JavaScript", "Web Development"),
        ("React JS", "Web Development"),
        ("Django Web Development", "Web Development"),
        ("MySQL Database", "Database"),
        ("Data Structures & Algorithms", "Computer Science"),
        ("Machine Learning", "Artificial Intelligence"),
        ("Artificial Intelligence", "Artificial Intelligence"),
        ("Data Science", "Data Science"),
        ("Python for Data Science", "Data Science"),
        ("Power BI", "Data Analytics"),
        ("Excel for Beginners", "Productivity"),
        ("Cyber Security", "Cyber Security"),
        ("Cloud Computing", "Cloud Computing"),
        ("Computer Networks", "Computer Science"),
        ("Operating Systems", "Computer Science"),
        ("Software Engineering", "Software Development"),
        ("UI/UX Design", "Design"),
        ("Git & GitHub", "Development Tools"),
        ("Android App Development", "Mobile Development"),
    ]

    created = 0
    updated = 0

    for title, category in courses:
        course, was_created = Course.objects.update_or_create(
            title=title,
            defaults={
                "category": category,
                "short_description": f"Learn {title} step by step.",
                "description": (
                    f"This course introduces {title}, "
                    "covering essential concepts and practical skills."
                ),
                "instructor": faculty,
                "is_published": True,
            }
        )

        if was_created:
            created += 1
            print("Added:", title)
        else:
            updated += 1
            print("Updated:", title)

    print("\nCOURSE SETUP COMPLETED!")
    print("New courses:", created)
    print("Existing courses updated:", updated)
    print("Total courses in database:", Course.objects.count())
