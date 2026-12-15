
import os
from pathlib import Path

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "learnify.settings")
django.setup()

from django.conf import settings
from academy.models import Course, StudyMaterial

materials = {
    "Python Programming": "Python_Programming_Study_Notes.pdf",
    "Java Programming": "Java_Programming_Study_Notes.pdf",
    "C Programming": "C_Programming_Study_Notes.pdf",
    "C++ Programming": "Cpp_Programming_Study_Notes.pdf",
    "Web Development": "Web_Development_Study_Notes.pdf",
    "HTML & CSS": "HTML_CSS_Study_Notes.pdf",
    "JavaScript": "JavaScript_Study_Notes.pdf",
    "React JS": "React_JS_Study_Notes.pdf",
    "Django Web Development": "Django_Web_Development_Study_Notes.pdf",
    "MySQL Database": "MySQL_Database_Study_Notes.pdf",
    "Data Structures & Algorithms": "Data_Structures_Algorithms_Study_Notes.pdf",
    "Machine Learning": "Machine_Learning_Study_Notes.pdf",
    "Artificial Intelligence": "Artificial_Intelligence_Study_Notes.pdf",
    "Data Science": "Data_Science_Study_Notes.pdf",
    "Python for Data Science": "Python_for_Data_Science_Study_Notes.pdf",
    "Power BI": "Power_BI_Study_Notes.pdf",
    "Excel for Beginners": "Excel_for_Beginners_Study_Notes.pdf",
    "Cyber Security": "Cyber_Security_Study_Notes.pdf",
    "Cloud Computing": "Cloud_Computing_Study_Notes.pdf",
    "Computer Networks": "Computer_Networks_Study_Notes.pdf",
    "Operating Systems": "Operating_Systems_Study_Notes.pdf",
    "Software Engineering": "Software_Engineering_Study_Notes.pdf",
    "UI/UX Design": "UI_UX_Design_Study_Notes.pdf",
    "Git & GitHub": "Git_GitHub_Study_Notes.pdf",
    "Android App Development": "Android_App_Development_Study_Notes.pdf",
}

folder = Path(settings.MEDIA_ROOT) / "study_materials"

print("\nLEARNIFY STUDY MATERIAL UPLOAD\n")

added = 0
missing = 0

for course_title, filename in materials.items():
    file_path = folder / filename

    if not file_path.is_file():
        print(f"MISSING FILE: {filename}")
        missing += 1
        continue

    try:
        course = Course.objects.get(title=course_title)

        StudyMaterial.objects.update_or_create(
            course=course,
            title="Detailed Study Notes",
            defaults={
                "pdf_file": f"study_materials/{filename}"
            }
        )

        print(f"SUCCESS: {course_title}")
        added += 1

    except Course.DoesNotExist:
        print(f"COURSE NOT FOUND: {course_title}")
        missing += 1

print("\n------------------------------")
print(f"Successfully connected: {added}")
print(f"Missing files/courses: {missing}")
print("------------------------------")
