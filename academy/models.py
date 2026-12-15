
import uuid

from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.text import slugify


# ==========================================
# CUSTOM USER
# ==========================================

class User(AbstractUser):

    ROLE_CHOICES = [
        ("student", "Student"),
        ("faculty", "Faculty"),
        ("admin", "Admin"),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="student"
    )

    email = models.EmailField(unique=True)

    department = models.CharField(
        max_length=100,
        blank=True
    )

    faculty_id = models.CharField(
        max_length=50,
        blank=True
    )

    is_approved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.username} ({self.role})"


# ==========================================
# COURSE
# ==========================================

class Course(models.Model):

    title = models.CharField(max_length=200)

    slug = models.SlugField(
        max_length=220,
        unique=True,
        blank=True
    )

    category = models.CharField(max_length=100)

    short_description = models.CharField(max_length=300)

    description = models.TextField()

    thumbnail = models.ImageField(
        upload_to="course_thumbnails/",
        blank=True,
        null=True
    )

    instructor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="created_courses"
    )

    is_published = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):

        if not self.slug:
            base_slug = slugify(self.title) or "course"
            candidate = base_slug
            counter = 1

            while Course.objects.filter(
                slug=candidate
            ).exclude(pk=self.pk).exists():

                counter += 1
                candidate = f"{base_slug}-{counter}"

            self.slug = candidate

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["-created_at"]


# ==========================================
# VIDEO LESSONS
# ==========================================

class Lesson(models.Model):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="lessons"
    )

    title = models.CharField(max_length=200)

    video_url = models.URLField(blank=True)

    duration = models.CharField(max_length=50, blank=True)

    order = models.PositiveIntegerField(default=1)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["order"]


# ==========================================
# PDF STUDY MATERIALS
# ==========================================

class StudyMaterial(models.Model):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="materials"
    )

    title = models.CharField(max_length=200)

    pdf_file = models.FileField(
        upload_to="study_materials/"
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# ==========================================
# COURSE ENROLLMENT
# ==========================================

class Enrollment(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="enrollments"
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="enrollments"
    )

    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["student", "course"],
                name="unique_student_course"
            )
        ]

    def __str__(self):
        return f"{self.student} - {self.course}"


# ==========================================
# QUIZ
# ==========================================

class Quiz(models.Model):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="quizzes"
    )

    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# ==========================================
# QUIZ QUESTIONS
# ==========================================

class Question(models.Model):

    OPTION_CHOICES = [
        ("A", "Option A"),
        ("B", "Option B"),
        ("C", "Option C"),
        ("D", "Option D"),
    ]

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name="questions"
    )

    question_text = models.TextField()

    option_a = models.CharField(max_length=300)

    option_b = models.CharField(max_length=300)

    option_c = models.CharField(max_length=300)

    option_d = models.CharField(max_length=300)

    correct_option = models.CharField(
        max_length=1,
        choices=OPTION_CHOICES
    )

    def __str__(self):
        return self.question_text[:80]


# ==========================================
# QUIZ RESULTS
# ==========================================

class QuizResult(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="quiz_results"
    )

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name="results"
    )

    score = models.PositiveIntegerField(default=0)

    total_questions = models.PositiveIntegerField(default=0)

    completed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.quiz}"


# ==========================================
# CODING ASSESSMENTS
# ==========================================

class CodingAssessment(models.Model):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="coding_assessments"
    )

    title = models.CharField(max_length=200)

    problem_statement = models.TextField()

    input_description = models.TextField(blank=True)

    output_description = models.TextField(blank=True)

    test_cases = models.JSONField(
        default=list,
        blank=True
    )

    max_score = models.PositiveIntegerField(default=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# ==========================================
# CODING SUBMISSIONS
# ==========================================

class CodingSubmission(models.Model):

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("accepted", "Accepted"),
        ("rejected", "Rejected"),
        ("error", "Error"),
    ]

    assessment = models.ForeignKey(
        CodingAssessment,
        on_delete=models.CASCADE,
        related_name="submissions"
    )

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="coding_submissions"
    )

    source_code = models.TextField()

    language = models.CharField(max_length=50)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    score = models.PositiveIntegerField(default=0)

    feedback = models.TextField(blank=True)

    evaluated_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="evaluated_coding_submissions"
    )

    evaluated_at = models.DateTimeField(
        null=True,
        blank=True
    )

    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.assessment}"


# ==========================================
# LESSON PROGRESS
# ==========================================

class LessonProgress(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="lesson_progress"
    )

    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name="student_progress"
    )

    is_completed = models.BooleanField(default=False)

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["student", "lesson"],
                name="unique_student_lesson"
            )
        ]

    def __str__(self):
        return f"{self.student} - {self.lesson}"


# ==========================================
# CERTIFICATES
# ==========================================

class Certificate(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="certificates"
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="certificates"
    )

    # Faculty or admin who issued the certificate
    issued_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="issued_certificates"
    )

    certificate_id = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False
    )

    issued_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["student", "course"],
                name="unique_student_certificate"
            )
        ]

        ordering = ["-issued_at"]

    def __str__(self):
        return f"{self.student} - {self.course}"
