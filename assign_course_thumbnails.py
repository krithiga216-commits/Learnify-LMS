
import os
from pathlib import Path

from django.conf import settings
from django.db import transaction

from academy.models import Course


THUMBNAILS = {
    "Android App Development": "android-app-development.webp",
    "Artificial Intelligence": "artificial-intelligence.webp",
    "C Programming": "c-programming.webp",
    "Cloud Computing": "cloud-computing.webp",
    "Computer Networks": "computer-networks.webp",
    "C++ Programming": "cpp-programming.webp",
    "Cyber Security": "cyber-security.webp",
    "Data Science": "data-science.webp",
    "Data Structures & Algorithms": "data-structures-and-algorithms.webp",
    "Django Web Development": "django-web-development.webp",
    "Excel for Beginners": "excel-for-beginners.webp",
    "Git & GitHub": "git-and-github.webp",
    "HTML & CSS": "html-and-css.webp",
    "Java Programming": "java-programming.webp",
    "JavaScript": "javascript.webp",
    "Machine Learning": "machine-learning.webp",
    "MySQL Database": "mysql-database.webp",
    "Operating Systems": "operating-systems.webp",
    "Power BI": "power-bi.webp",
    "Python for Data Science": "python-for-data-science.webp",
    "Python Programming": "python-programming.webp",
    "React JS": "react-js.webp",
    "Software Engineering": "software-engineering.webp",
    "UI/UX Design": "ui-ux-design.webp",
    "Web Development": "web-development.webp",
}


media_folder = Path(settings.MEDIA_ROOT)
updated = 0
missing_courses = []
missing_images = []

with transaction.atomic():

    for course_title, filename in THUMBNAILS.items():

        image_path = media_folder / "course_thumbnails" / filename

        if not image_path.is_file():
            missing_images.append(filename)
            continue

        try:
            course = Course.objects.get(title__iexact=course_title)
        except Course.DoesNotExist:
            missing_courses.append(course_title)
            continue

        course.thumbnail.name = f"course_thumbnails/{filename}"
        course.save(update_fields=["thumbnail"])

        updated += 1
        print(f"Assigned: {course_title} -> {filename}")


print("\n========== THUMBNAIL ASSIGNMENT REPORT ==========")
print(f"Successfully assigned: {updated}/25")

if missing_courses:
    print("\nCourses not found:")
    for item in missing_courses:
        print("-", item)

if missing_images:
    print("\nImages not found:")
    for item in missing_images:
        print("-", item)

if updated == 25:
    print("\nSUCCESS! All 25 course thumbnails are assigned.")
