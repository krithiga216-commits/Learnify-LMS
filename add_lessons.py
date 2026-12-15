
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "learnify.settings")
django.setup()

from academy.models import Course, Lesson

course = Course.objects.get(
    title__iexact="Python Programming"
)

lessons = [
    {
        "title": "Python Fundamentals - freeCodeCamp",
        "video_url": "https://www.youtube.com/embed/rfscVS0vtbw",
        "duration": "4 hours",
        "order": 1,
    },
    {
        "title": "Python Programming Basics - Mosh",
        "video_url": "https://www.youtube.com/embed/_uQrJ0TkZlc",
        "duration": "6 hours",
        "order": 2,
    },
    {
        "title": "Python Tutorial for Beginners - Harry",
        "video_url": "https://www.youtube.com/embed/EyEqWFvLDT8",
        "duration": "Beginner tutorial",
        "order": 3,
    },
]

for item in lessons:
    Lesson.objects.update_or_create(
        course=course,
        order=item["order"],
        defaults={
            "title": item["title"],
            "video_url": item["video_url"],
            "duration": item["duration"],
        }
    )

print("Python lessons added successfully!")
print("Total Python lessons:", course.lessons.count())



import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "learnify.settings")
django.setup()

from academy.models import Course, Lesson

lesson_data = {
    "Java Programming": [
        ("Java Introduction and Fundamentals",
         "https://www.youtube.com/results?search_query=Java+programming+full+course+freeCodeCamp",
         "Beginner"),
        ("Java OOP Concepts",
         "https://www.youtube.com/results?search_query=Java+object+oriented+programming+tutorial",
         "Beginner"),
        ("Java Practical Projects",
         "https://www.youtube.com/results?search_query=Java+beginner+projects+tutorial",
         "Practice"),
    ],

    "C Programming": [
        ("Introduction to C Programming",
         "https://www.youtube.com/results?search_query=C+programming+full+course+freeCodeCamp",
         "Beginner"),
        ("C Functions and Arrays",
         "https://www.youtube.com/results?search_query=C+programming+functions+arrays+tutorial",
         "Core concepts"),
        ("C Programming Practical Examples",
         "https://www.youtube.com/results?search_query=C+programming+beginner+projects",
         "Practice"),
    ],

    "C++ Programming": [
        ("C++ Introduction and Fundamentals",
         "https://www.youtube.com/results?search_query=C%2B%2B+programming+full+course",
         "Beginner"),
        ("C++ Object Oriented Programming",
         "https://www.youtube.com/results?search_query=C%2B%2B+OOP+tutorial",
         "Core concepts"),
        ("C++ Practical Projects",
         "https://www.youtube.com/results?search_query=C%2B%2B+beginner+projects",
         "Practice"),
    ],

    "Web Development": [
        ("Introduction to Web Development",
         "https://www.youtube.com/results?search_query=web+development+full+course+beginner",
         "Beginner"),
        ("Frontend and Backend Development",
         "https://www.youtube.com/results?search_query=frontend+backend+web+development+tutorial",
         "Core concepts"),
        ("Build Your First Website",
         "https://www.youtube.com/results?search_query=build+a+website+HTML+CSS+JavaScript+project",
         "Practice"),
    ],
}

for course_title, lessons in lesson_data.items():

    course = Course.objects.get(title=course_title)

    for order, (title, video_url, duration) in enumerate(lessons, start=1):

        Lesson.objects.update_or_create(
            course=course,
            order=order,
            defaults={
                "title": title,
                "video_url": video_url,
                "duration": duration,
            }
        )

    print("Lessons added:", course_title)

print("\nBATCH COMPLETED!")



import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "learnify.settings")
django.setup()

from academy.models import Course, Lesson

lesson_data = {
    "HTML & CSS": [
        ("HTML Fundamentals", "https://www.youtube.com/results?search_query=HTML+full+course+beginner", "Beginner"),
        ("CSS Styling and Layouts", "https://www.youtube.com/results?search_query=CSS+full+course+beginner", "Core concepts"),
        ("Build a Responsive Website", "https://www.youtube.com/results?search_query=responsive+website+HTML+CSS+project", "Practice"),
    ],
    "JavaScript": [
        ("JavaScript Fundamentals", "https://www.youtube.com/results?search_query=JavaScript+full+course+beginner", "Beginner"),
        ("DOM and Events", "https://www.youtube.com/results?search_query=JavaScript+DOM+events+tutorial", "Core concepts"),
        ("JavaScript Projects", "https://www.youtube.com/results?search_query=JavaScript+beginner+projects", "Practice"),
    ],
    "React JS": [
        ("React Introduction", "https://www.youtube.com/results?search_query=React+JS+full+course+beginner", "Beginner"),
        ("React Components and Hooks", "https://www.youtube.com/results?search_query=React+components+hooks+tutorial", "Core concepts"),
        ("Build a React Project", "https://www.youtube.com/results?search_query=React+JS+beginner+project", "Practice"),
    ],
    "Django Web Development": [
        ("Django Fundamentals", "https://www.youtube.com/results?search_query=Django+full+course+beginner", "Beginner"),
        ("Django Models and Views", "https://www.youtube.com/results?search_query=Django+models+views+tutorial", "Core concepts"),
        ("Build a Django Project", "https://www.youtube.com/results?search_query=Django+beginner+project", "Practice"),
    ],
}

for course_title, lessons in lesson_data.items():
    course = Course.objects.get(title=course_title)

    for order, (title, video_url, duration) in enumerate(lessons, start=1):
        Lesson.objects.update_or_create(
            course=course,
            order=order,
            defaults={
                "title": title,
                "video_url": video_url,
                "duration": duration,
            }
        )

    print("Lessons added:", course_title)

print("\nBATCH COMPLETED!")



import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "learnify.settings")
django.setup()

from academy.models import Course, Lesson

lesson_data = {
    "MySQL Database": [
        ("Introduction to MySQL", "https://www.youtube.com/results?search_query=MySQL+full+course+beginner", "Beginner"),
        ("SQL Queries and Joins", "https://www.youtube.com/results?search_query=MySQL+queries+joins+tutorial", "Core concepts"),
        ("MySQL Database Project", "https://www.youtube.com/results?search_query=MySQL+database+beginner+project", "Practice"),
    ],
    "Data Structures & Algorithms": [
        ("Introduction to Data Structures", "https://www.youtube.com/results?search_query=data+structures+full+course", "Beginner"),
        ("Searching and Sorting Algorithms", "https://www.youtube.com/results?search_query=searching+sorting+algorithms+tutorial", "Core concepts"),
        ("Problem Solving with DSA", "https://www.youtube.com/results?search_query=data+structures+algorithms+practice", "Practice"),
    ],
    "Machine Learning": [
        ("Introduction to Machine Learning", "https://www.youtube.com/results?search_query=machine+learning+full+course+beginner", "Beginner"),
        ("Regression and Classification", "https://www.youtube.com/results?search_query=machine+learning+regression+classification", "Core concepts"),
        ("Machine Learning Project", "https://www.youtube.com/results?search_query=machine+learning+beginner+project", "Practice"),
    ],
    "Artificial Intelligence": [
        ("Introduction to Artificial Intelligence", "https://www.youtube.com/results?search_query=artificial+intelligence+full+course", "Beginner"),
        ("AI Concepts and Applications", "https://www.youtube.com/results?search_query=artificial+intelligence+concepts+tutorial", "Core concepts"),
        ("Build a Simple AI Project", "https://www.youtube.com/results?search_query=artificial+intelligence+beginner+project", "Practice"),
    ],
}

for course_title, lessons in lesson_data.items():
    course = Course.objects.get(title=course_title)

    for order, (title, video_url, duration) in enumerate(lessons, start=1):
        Lesson.objects.update_or_create(
            course=course,
            order=order,
            defaults={
                "title": title,
                "video_url": video_url,
                "duration": duration,
            }
        )

    print("Lessons added:", course_title)

print("\nBATCH COMPLETED!")


import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "learnify.settings")
django.setup()

from academy.models import Course, Lesson

lesson_data = {
    "Data Science": [
        ("Introduction to Data Science", "https://www.youtube.com/results?search_query=data+science+full+course+beginner", "Beginner"),
        ("Data Analysis and Visualization", "https://www.youtube.com/results?search_query=data+analysis+visualization+tutorial", "Core concepts"),
        ("Data Science Practical Project", "https://www.youtube.com/results?search_query=data+science+beginner+project", "Practice"),
    ],
    "Python for Data Science": [
        ("Python Libraries for Data Science", "https://www.youtube.com/results?search_query=python+numpy+pandas+matplotlib+course", "Beginner"),
        ("Data Analysis with Pandas", "https://www.youtube.com/results?search_query=pandas+data+analysis+tutorial", "Core concepts"),
        ("Python Data Science Project", "https://www.youtube.com/results?search_query=python+data+science+project+beginner", "Practice"),
    ],
    "Power BI": [
        ("Introduction to Power BI", "https://www.youtube.com/results?search_query=power+bi+full+course+beginner", "Beginner"),
        ("Power BI Data Modeling and DAX", "https://www.youtube.com/results?search_query=power+bi+DAX+data+modeling+tutorial", "Core concepts"),
        ("Build an Interactive Power BI Dashboard", "https://www.youtube.com/results?search_query=power+bi+dashboard+project", "Practice"),
    ],
    "Excel for Beginners": [
        ("Excel Fundamentals", "https://www.youtube.com/results?search_query=excel+full+course+beginner", "Beginner"),
        ("Excel Formulas and Functions", "https://www.youtube.com/results?search_query=excel+formulas+functions+tutorial", "Core concepts"),
        ("Excel Practical Exercises", "https://www.youtube.com/results?search_query=excel+beginner+practical+project", "Practice"),
    ],
}

for course_title, lessons in lesson_data.items():
    course = Course.objects.get(title=course_title)

    for order, (title, video_url, duration) in enumerate(lessons, start=1):
        Lesson.objects.update_or_create(
            course=course,
            order=order,
            defaults={
                "title": title,
                "video_url": video_url,
                "duration": duration,
            }
        )

    print("Lessons added:", course_title)

print("\nBATCH COMPLETED!")


import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "learnify.settings")
django.setup()

from academy.models import Course, Lesson

lesson_data = {
    "Cyber Security": [
        ("Introduction to Cyber Security", "https://www.youtube.com/results?search_query=cyber+security+full+course+beginner", "Beginner"),
        ("Network Security Fundamentals", "https://www.youtube.com/results?search_query=network+security+fundamentals+tutorial", "Core concepts"),
        ("Cyber Security Careers and Best Practices", "https://www.youtube.com/results?search_query=cyber+security+best+practices+beginner", "Practice"),
    ],
    "Cloud Computing": [
        ("Introduction to Cloud Computing", "https://www.youtube.com/results?search_query=cloud+computing+full+course+beginner", "Beginner"),
        ("Cloud Services and Architecture", "https://www.youtube.com/results?search_query=cloud+computing+services+architecture+tutorial", "Core concepts"),
        ("Cloud Computing Practical Project", "https://www.youtube.com/results?search_query=cloud+computing+beginner+project", "Practice"),
    ],
    "Computer Networks": [
        ("Introduction to Computer Networks", "https://www.youtube.com/results?search_query=computer+networks+full+course", "Beginner"),
        ("TCP IP and Network Protocols", "https://www.youtube.com/results?search_query=TCP+IP+network+protocols+tutorial", "Core concepts"),
        ("Computer Networks Practical Concepts", "https://www.youtube.com/results?search_query=computer+networking+practical+tutorial", "Practice"),
    ],
    "Operating Systems": [
        ("Introduction to Operating Systems", "https://www.youtube.com/results?search_query=operating+systems+full+course", "Beginner"),
        ("Process Management and Memory", "https://www.youtube.com/results?search_query=operating+system+process+memory+management", "Core concepts"),
        ("Operating Systems Case Studies", "https://www.youtube.com/results?search_query=operating+systems+practical+examples", "Practice"),
    ],
}

for course_title, lessons in lesson_data.items():
    course = Course.objects.get(title=course_title)

    for order, (title, video_url, duration) in enumerate(lessons, start=1):
        Lesson.objects.update_or_create(
            course=course,
            order=order,
            defaults={
                "title": title,
                "video_url": video_url,
                "duration": duration,
            }
        )

    print("Lessons added:", course_title)

print("\nBATCH COMPLETED!")


import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "learnify.settings")
django.setup()

from academy.models import Course, Lesson

lesson_data = {
    "Software Engineering": [
        ("Introduction to Software Engineering", "https://www.youtube.com/results?search_query=software+engineering+full+course", "Beginner"),
        ("SDLC and Software Development Models", "https://www.youtube.com/results?search_query=SDLC+software+development+models+tutorial", "Core concepts"),
        ("Software Engineering Project Planning", "https://www.youtube.com/results?search_query=software+engineering+project+planning+tutorial", "Practice"),
    ],
    "UI/UX Design": [
        ("Introduction to UI and UX Design", "https://www.youtube.com/results?search_query=UI+UX+design+full+course+beginner", "Beginner"),
        ("Wireframing and Prototyping", "https://www.youtube.com/results?search_query=wireframing+prototyping+tutorial", "Core concepts"),
        ("Design a Website Interface", "https://www.youtube.com/results?search_query=UI+UX+website+design+project", "Practice"),
    ],
    "Git & GitHub": [
        ("Introduction to Git and GitHub", "https://www.youtube.com/results?search_query=git+github+full+course+beginner", "Beginner"),
        ("Git Commands and Branching", "https://www.youtube.com/results?search_query=git+commands+branching+tutorial", "Core concepts"),
        ("Collaborative Development with GitHub", "https://www.youtube.com/results?search_query=github+collaboration+project+tutorial", "Practice"),
    ],
    "Android App Development": [
        ("Introduction to Android Development", "https://www.youtube.com/results?search_query=android+app+development+full+course+beginner", "Beginner"),
        ("Android UI and App Components", "https://www.youtube.com/results?search_query=android+UI+app+components+tutorial", "Core concepts"),
        ("Build Your First Android App", "https://www.youtube.com/results?search_query=android+beginner+app+project", "Practice"),
    ],
}

for course_title, lessons in lesson_data.items():
    course = Course.objects.get(title=course_title)

    for order, (title, video_url, duration) in enumerate(lessons, start=1):
        Lesson.objects.update_or_create(
            course=course,
            order=order,
            defaults={
                "title": title,
                "video_url": video_url,
                "duration": duration,
            }
        )

    print("Lessons added:", course_title)

print("\nALL 25 COURSES COMPLETED!")
