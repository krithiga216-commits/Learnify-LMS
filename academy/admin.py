
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import (
    User,
    Course,
    Lesson,
    StudyMaterial,
    Enrollment,
    Quiz,
    Question,
    QuizResult,
    CodingAssessment,
    CodingSubmission,
    LessonProgress,
    Certificate,
)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = (
        "username",
        "email",
        "role",
        "department",
        "is_approved",
        "is_active",
    )
    list_filter = ("role", "is_approved", "is_active")
    search_fields = ("username", "email", "faculty_id")
    fieldsets = UserAdmin.fieldsets + (
        ("LEARNIFY details", {
            "fields": ("role", "department", "faculty_id", "is_approved")
        }),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("LEARNIFY details", {
            "fields": ("email", "role", "department", "faculty_id", "is_approved")
        }),
    )


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 0


class StudyMaterialInline(admin.TabularInline):
    model = StudyMaterial
    extra = 0


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 0


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "instructor", "is_published", "created_at")
    list_filter = ("category", "is_published")
    search_fields = ("title", "category", "instructor__username")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [LessonInline, StudyMaterialInline]


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ("title", "course", "created_at")
    search_fields = ("title", "course__title")
    inlines = [QuestionInline]


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("student", "course", "enrolled_at")
    search_fields = ("student__username", "course__title")


@admin.register(QuizResult)
class QuizResultAdmin(admin.ModelAdmin):
    list_display = ("student", "quiz", "score", "total_questions", "completed_at")
    list_filter = ("completed_at",)


@admin.register(CodingAssessment)
class CodingAssessmentAdmin(admin.ModelAdmin):
    list_display = ("title", "course", "created_at")


@admin.register(CodingSubmission)
class CodingSubmissionAdmin(admin.ModelAdmin):
    list_display = ("student", "assessment", "language", "status", "score")
    list_filter = ("status", "language")


@admin.register(LessonProgress)
class LessonProgressAdmin(admin.ModelAdmin):
    list_display = ("student", "lesson", "is_completed", "completed_at")
    list_filter = ("is_completed",)


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ("student", "course", "certificate_id", "issued_at")
    readonly_fields = ("certificate_id", "issued_at")
