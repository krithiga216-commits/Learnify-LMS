
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError

from .models import (
    User,
    Course,
    Lesson,
    StudyMaterial,
    Quiz,
    CodingAssessment,
)


class StudentFacultyRegistrationForm(UserCreationForm):
    name = forms.CharField(max_length=150, required=True)
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(
        choices=[
            ("student", "Student"),
            ("faculty", "Faculty"),
        ]
    )
    department = forms.CharField(max_length=100, required=False)
    faculty_id = forms.CharField(max_length=50, required=False)

    class Meta:
        model = User
        fields = (
            "name",
            "username",
            "email",
            "role",
            "department",
            "faculty_id",
            "password1",
            "password2",
        )

    def clean_email(self):
        email = self.cleaned_data["email"].lower().strip()
        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError("This email address is already registered.")
        return email

    def clean(self):
        cleaned = super().clean()
        role = cleaned.get("role")
        faculty_id = cleaned.get("faculty_id")

        if role == "faculty" and not faculty_id:
            self.add_error("faculty_id", "Faculty ID is required.")

        if role == "student":
            cleaned["faculty_id"] = ""

        return cleaned

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data["name"].strip()
        user.email = self.cleaned_data["email"]
        user.role = self.cleaned_data["role"]
        user.department = self.cleaned_data.get("department", "")
        user.faculty_id = self.cleaned_data.get("faculty_id", "")

        # Students can use their account immediately.
        # Faculty accounts require administrator approval.
        user.is_approved = user.role == "student"

        if commit:
            user.save()

        return user


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = [
            "title",
            "category",
            "short_description",
            "description",
            "thumbnail",
            "is_published",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 5}),
            "short_description": forms.Textarea(attrs={"rows": 2}),
        }


class LessonForm(forms.ModelForm):
    class Meta:
        model = Lesson
        fields = ["title", "video_url", "duration", "order"]


class StudyMaterialForm(forms.ModelForm):
    class Meta:
        model = StudyMaterial
        fields = ["title", "pdf_file"]

    def clean_pdf_file(self):
        file = self.cleaned_data.get("pdf_file")
        if file and not file.name.lower().endswith(".pdf"):
            raise ValidationError("Please upload a PDF file.")
        return file


class QuizForm(forms.ModelForm):
    class Meta:
        model = Quiz
        fields = ["title", "description"]


class CodingAssessmentForm(forms.ModelForm):
    class Meta:
        model = CodingAssessment
        fields = [
            "title",
            "problem_statement",
            "input_description",
            "output_description",
            "test_cases",
        ]
        widgets = {
            "problem_statement": forms.Textarea(attrs={"rows": 5}),
            "input_description": forms.Textarea(attrs={"rows": 3}),
            "output_description": forms.Textarea(attrs={"rows": 3}),
            "test_cases": forms.Textarea(attrs={"rows": 4}),
        }

    def clean_test_cases(self):
        import json

        value = self.cleaned_data.get("test_cases")
        if isinstance(value, str):
            try:
                value = json.loads(value)
            except json.JSONDecodeError:
                raise ValidationError("Enter valid JSON for test cases.")

        if not isinstance(value, list):
            raise ValidationError("Test cases must be a JSON list.")

        return value
