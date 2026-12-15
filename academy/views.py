
from pathlib import Path

from django.conf import settings
from django.http import (
    FileResponse,
    HttpResponseForbidden,
    JsonResponse,
)
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST, require_GET

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib.colors import HexColor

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

from .forms import (
    StudentFacultyRegistrationForm,
    CourseForm,
    LessonForm,
    StudyMaterialForm,
    QuizForm,
    CodingAssessmentForm,
)


# =====================================================
# ROLE PROTECTION
# =====================================================

def role_required(*allowed_roles):

    def decorator(view_func):

        @login_required
        def wrapper(request, *args, **kwargs):

            if (
                request.user.role not in allowed_roles
                and not request.user.is_superuser
            ):
                return HttpResponseForbidden(
                    "You do not have permission to access this page."
                )

            if (
                request.user.role == "faculty"
                and not request.user.is_approved
            ):
                return redirect("pending_approval")

            return view_func(request, *args, **kwargs)

        return wrapper

    return decorator


# =====================================================
# PUBLIC PAGES
# =====================================================

def home(request):

    featured_courses = Course.objects.filter(
        is_published=True
    )[:6]

    return render(request, "academy/home.html", {
        "featured_courses": featured_courses,
    })


def about(request):
    return render(request, "academy/about.html")


def features(request):
    return render(request, "academy/features.html")


def course_list(request):

    courses = Course.objects.filter(
        is_published=True
    ).select_related("instructor")

    search = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()

    if search:
        courses = courses.filter(title__icontains=search)

    if category:
        courses = courses.filter(category__iexact=category)

    categories = (
        Course.objects
        .filter(is_published=True)
        .values_list("category", flat=True)
        .distinct()
    )

    return render(request, "academy/courses.html", {
        "courses": courses,
        "categories": categories,
        "search_query": search,
        "selected_category": category,
    })


def course_details(request, slug):

    course = get_object_or_404(
        Course,
        slug=slug,
        is_published=True
    )

    lessons = course.lessons.all()
    materials = course.materials.all()

    is_enrolled = False

    if request.user.is_authenticated:
        is_enrolled = Enrollment.objects.filter(
            student=request.user,
            course=course
        ).exists()

    return render(request, "academy/course_details.html", {
        "course": course,
        "lessons": lessons,
        "materials": materials,
        "is_enrolled": is_enrolled,
    })


# =====================================================
# REGISTER
# =====================================================

def register_view(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":

        form = StudentFacultyRegistrationForm(request.POST)

        if form.is_valid():

            user = form.save()

            if user.role == "faculty":

                messages.success(
                    request,
                    "Registration submitted. Wait for administrator approval."
                )

                return redirect("login")

            messages.success(
                request,
                "Registration successful. Please log in."
            )

            return redirect("login")

    else:
        form = StudentFacultyRegistrationForm()

    return render(request, "academy/register.html", {
        "form": form,
    })


# =====================================================
# LOGIN
# =====================================================

def login_view(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":

        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        selected_role = request.POST.get("role", "").strip().lower()

        user = User.objects.filter(
            email__iexact=email
        ).first()

        if not user:

            messages.error(
                request,
                "Invalid email address or password."
            )

        elif not user.check_password(password):

            messages.error(
                request,
                "Invalid email address or password."
            )

        elif not user.is_active:

            messages.error(
                request,
                "Your account is inactive."
            )

        elif selected_role == "admin":

            if not user.is_superuser:

                messages.error(
                    request,
                    "You do not have administrator access."
                )

            else:

                authenticated_user = authenticate(
                    request,
                    username=user.get_username(),
                    password=password
                )

                if authenticated_user:
                    login(request, authenticated_user)
                    return redirect("admin_dashboard")

                messages.error(
                    request,
                    "Unable to authenticate this administrator account."
                )

        elif selected_role not in ("student", "faculty"):

            messages.error(
                request,
                "Please select a valid account type."
            )

        elif user.is_superuser or user.role != selected_role:

            messages.error(
                request,
                "Please select the correct account type."
            )

        elif (
            selected_role == "faculty"
            and not user.is_approved
        ):

            messages.warning(
                request,
                "Your faculty account is waiting for approval."
            )

            return redirect("pending_approval")

        else:

            authenticated_user = authenticate(
                request,
                username=user.get_username(),
                password=password
            )

            if authenticated_user:
                login(request, authenticated_user)
                return redirect("dashboard")

            messages.error(
                request,
                "Unable to authenticate your account."
            )

    return render(request, "academy/login.html")


# =====================================================
# LOGOUT
# =====================================================

@login_required
def logout_view(request):

    logout(request)

    messages.success(
        request,
        "You have logged out successfully."
    )

    return redirect("home")


# =====================================================
# DASHBOARD REDIRECTION
# =====================================================

@login_required
def dashboard_redirect(request):

    if request.user.is_superuser or request.user.role == "admin":
        return redirect("admin_dashboard")

    if request.user.role == "faculty":

        if not request.user.is_approved:
            return redirect("pending_approval")

        return redirect("faculty_dashboard")

    return redirect("student_dashboard")


# =====================================================
# FACULTY APPROVAL PAGE
# =====================================================

@login_required
def pending_approval(request):

    if request.user.role != "faculty":
        return redirect("dashboard")

    if request.user.is_approved:
        return redirect("faculty_dashboard")

    return render(request, "academy/pending_approval.html")


# =====================================================
# STUDENT ENROLLMENT
# =====================================================

@role_required("student")
@require_POST
def enroll_course(request, slug):

    course = get_object_or_404(
        Course,
        slug=slug,
        is_published=True
    )

    try:

        Enrollment.objects.get_or_create(
            student=request.user,
            course=course
        )

        messages.success(
            request,
            "You are successfully enrolled."
        )

    except IntegrityError:

        messages.info(
            request,
            "You are already enrolled."
        )

    return redirect("course_learning", slug=course.slug)


# =====================================================
# STUDENT DASHBOARD
# =====================================================

@role_required("student")
def student_dashboard(request):

    enrollments = (
        Enrollment.objects
        .filter(student=request.user)
        .select_related("course")
        .order_by("-enrolled_at")
    )

    for enrollment in enrollments:

        total = enrollment.course.lessons.count()

        completed = LessonProgress.objects.filter(
            student=request.user,
            lesson__course=enrollment.course,
            is_completed=True
        ).count()

        remaining = max(total - completed, 0)

        progress_percentage = (
            round((completed / total) * 100)
            if total > 0 else 0
        )

        enrollment.total_lessons = total
        enrollment.completed_lessons = completed
        enrollment.remaining_lessons = remaining
        enrollment.progress = progress_percentage

    coding_submissions = (
        CodingSubmission.objects
        .filter(student=request.user)
        .select_related(
            "assessment",
            "assessment__course",
            "evaluated_by"
        )
        .order_by("-submitted_at")
    )

    context = {
        "total_enrollments": enrollments.count(),

        "completed_lessons": LessonProgress.objects.filter(
            student=request.user,
            is_completed=True
        ).count(),

        "total_submissions": coding_submissions.count(),

        "total_certificates": Certificate.objects.filter(
            student=request.user
        ).count(),

        "enrollments": enrollments,
        "coding_submissions": coding_submissions,
    }

    return render(
        request,
        "academy/student_dashboard.html",
        context
    )


# =====================================================
# COURSE LEARNING
# =====================================================

@role_required("student")
def course_learning(request, slug):

    course = get_object_or_404(
        Course,
        slug=slug,
        is_published=True
    )

    enrolled = Enrollment.objects.filter(
        student=request.user,
        course=course
    ).exists()

    if not enrolled:

        messages.warning(
            request,
            "Please enroll before accessing lessons."
        )

        return redirect("course_details", slug=course.slug)

    completed_lesson_ids = set(
        LessonProgress.objects.filter(
            student=request.user,
            lesson__course=course,
            is_completed=True
        ).values_list("lesson_id", flat=True)
    )

    return render(request, "academy/course_learning.html", {
        "course": course,
        "lessons": course.lessons.all(),
        "materials": course.materials.all(),
        "quizzes": course.quizzes.all(),
        "coding_assessments": course.coding_assessments.all(),
        "completed_lesson_ids": completed_lesson_ids,
    })


# =====================================================
# MARK LESSON COMPLETE
# =====================================================

@role_required("student")
@require_POST
def complete_lesson(request, lesson_id):

    lesson = get_object_or_404(
        Lesson,
        pk=lesson_id
    )

    if not Enrollment.objects.filter(
        student=request.user,
        course=lesson.course
    ).exists():

        return HttpResponseForbidden(
            "You are not enrolled in this course."
        )

    progress, created = LessonProgress.objects.get_or_create(
        student=request.user,
        lesson=lesson
    )

    progress.is_completed = True
    progress.completed_at = timezone.now()
    progress.save()

    messages.success(
        request,
        "Lesson marked as completed."
    )

    return redirect(
        "course_learning",
        slug=lesson.course.slug
    )


# =====================================================
# QUIZ
# =====================================================

@role_required("student")
def take_quiz(request, quiz_id):

    quiz = get_object_or_404(
        Quiz.objects.select_related("course"),
        pk=quiz_id
    )

    if not Enrollment.objects.filter(
        student=request.user,
        course=quiz.course
    ).exists():

        return HttpResponseForbidden(
            "You must enroll in this course first."
        )

    questions = quiz.questions.all()

    if request.method == "POST":

        correct_count = 0
        total_questions = questions.count()
        answer_results = []

        for question in questions:

            selected = request.POST.get(
                f"question_{question.id}",
                ""
            ).upper()

            is_correct = selected == question.correct_option

            if is_correct:
                correct_count += 1

            answer_results.append({
                "question": question,
                "selected": selected,
                "is_correct": is_correct,
            })

        result = QuizResult.objects.create(
            student=request.user,
            quiz=quiz,
            score=correct_count,
            total_questions=total_questions,
        )

        return render(
            request,
            "academy/quiz_result.html",
            {
                "quiz": quiz,
                "result": result,
                "score": correct_count,
                "total_questions": total_questions,
                "correct_count": correct_count,
                "wrong_count": total_questions - correct_count,
                "answer_results": answer_results,
            }
        )

    return render(request, "academy/quiz.html", {
        "quiz": quiz,
        "questions": questions,
    })


# =====================================================
# CODING ASSESSMENT
# =====================================================

@role_required("student")
def coding_assessment(request, assessment_id):

    assessment = get_object_or_404(
        CodingAssessment.objects.select_related("course"),
        pk=assessment_id
    )

    if not Enrollment.objects.filter(
        student=request.user,
        course=assessment.course
    ).exists():

        return HttpResponseForbidden(
            "Enroll in this course first."
        )

    if request.method == "POST":

        source_code = request.POST.get(
            "source_code", ""
        ).strip()

        language = request.POST.get(
            "language", ""
        ).strip()

        if not source_code or not language:

            messages.error(
                request,
                "Please enter your code and select a language."
            )

        else:

            CodingSubmission.objects.create(
                assessment=assessment,
                student=request.user,
                source_code=source_code,
                language=language,
                status="pending",
            )

            messages.success(
                request,
                "Your coding solution has been submitted successfully. "
                "Your faculty will review it."
            )

            return redirect(
                "coding_assessment",
                assessment_id=assessment.id
            )

    submissions = CodingSubmission.objects.filter(
        assessment=assessment,
        student=request.user
    ).order_by("-submitted_at")

    return render(
        request,
        "academy/coding_assessment.html",
        {
            "assessment": assessment,
            "submissions": submissions,
        }
    )


# =====================================================
# STUDENT CODING RESULTS
# =====================================================

@role_required("student")
def student_coding_results(request):

    submissions = (
        CodingSubmission.objects
        .filter(student=request.user)
        .select_related(
            "assessment",
            "assessment__course",
            "evaluated_by"
        )
        .order_by("-submitted_at")
    )

    context = {
        "submissions": submissions,
        "total_submissions": submissions.count(),
        "accepted_count": submissions.filter(
            status="accepted"
        ).count(),
        "pending_count": submissions.filter(
            status="pending"
        ).count(),
    }

    return render(
        request,
        "academy/student_coding_results.html",
        context
    )


# =====================================================
# FACULTY CODING SUBMISSIONS
# =====================================================

@role_required("faculty")
def faculty_coding_submissions(request):

    submissions = CodingSubmission.objects.filter(
        assessment__course__instructor=request.user
    ).select_related(
        "student",
        "assessment",
        "assessment__course",
        "evaluated_by"
    ).order_by("-submitted_at")

    return render(request, "academy/faculty_coding_submissions.html", {
        "submissions": submissions,
    })


# =====================================================
# EVALUATE CODING SUBMISSION
# =====================================================

@role_required("faculty")
@require_POST
def evaluate_coding_submission(request, submission_id):

    submission = get_object_or_404(
        CodingSubmission.objects.select_related(
            "assessment",
            "assessment__course",
            "student"
        ),
        pk=submission_id,
        assessment__course__instructor=request.user
    )

    status = request.POST.get("status", "").strip()
    feedback = request.POST.get("feedback", "").strip()

    try:
        score = int(request.POST.get("score", ""))

    except (TypeError, ValueError):

        messages.error(
            request,
            "Please enter a valid score."
        )

        return redirect("faculty_coding_submissions")

    allowed_statuses = ("accepted", "rejected", "error")

    if status not in allowed_statuses:

        messages.error(
            request,
            "Please select a valid evaluation status."
        )

    elif score < 0 or score > submission.assessment.max_score:

        messages.error(
            request,
            f"Marks must be between 0 and "
            f"{submission.assessment.max_score}."
        )

    elif status == "accepted" and score == 0:

        messages.error(
            request,
            "An accepted submission must have marks greater than zero."
        )

    elif status in ("rejected", "error") and score != 0:

        messages.error(
            request,
            "Rejected or error submissions must receive zero marks."
        )

    else:

        submission.status = status
        submission.score = score
        submission.feedback = feedback
        submission.evaluated_by = request.user
        submission.evaluated_at = timezone.now()

        submission.save(
            update_fields=[
                "status",
                "score",
                "feedback",
                "evaluated_by",
                "evaluated_at",
            ]
        )

        messages.success(
            request,
            "Coding submission evaluated successfully."
        )

    return redirect("faculty_coding_submissions")


# =====================================================
# CERTIFICATE ELIGIBILITY
# =====================================================

def check_certificate_eligibility(student, course):

    reasons = []

    # 1. Student must be enrolled.
    is_enrolled = Enrollment.objects.filter(
        student=student,
        course=course
    ).exists()

    if not is_enrolled:
        reasons.append(
            "Student is not enrolled in this course."
        )

    # 2. Every quiz must have been attempted.
    quizzes = Quiz.objects.filter(course=course)

    if not quizzes.exists():

        quiz_completed = False

        reasons.append(
            "No quiz is available for this course."
        )

    else:

        quiz_completed = True

        for quiz in quizzes:

            attempted = QuizResult.objects.filter(
                student=student,
                quiz=quiz
            ).exists()

            if not attempted:

                quiz_completed = False

                reasons.append(
                    f"Quiz '{quiz.title}' has not been attempted."
                )

    # 3. Every coding assessment must have an accepted submission.
    assessments = CodingAssessment.objects.filter(
        course=course
    )

    if not assessments.exists():

        coding_completed = False

        reasons.append(
            "No coding assessment is available for this course."
        )

    else:

        coding_completed = True

        for assessment in assessments:

            accepted = CodingSubmission.objects.filter(
                student=student,
                assessment=assessment,
                status="accepted"
            ).exists()

            if not accepted:

                coding_completed = False

                reasons.append(
                    f"Coding assessment '{assessment.title}' "
                    "has not been accepted by faculty."
                )

    eligible = (
        is_enrolled
        and quiz_completed
        and coding_completed
    )

    return {
        "eligible": eligible,
        "is_enrolled": is_enrolled,
        "quiz_completed": quiz_completed,
        "coding_completed": coding_completed,
        "reasons": reasons,
    }


# =====================================================
# GENERATE AND SAVE CERTIFICATE PDF
# =====================================================

def generate_certificate_pdf(certificate):

    certificate_folder = (
        Path(settings.MEDIA_ROOT) / "certificates"
    )

    certificate_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    file_name = (
        f"Learnify_Certificate_{certificate.certificate_id}.pdf"
    )

    file_path = certificate_folder / file_name

    page_size = landscape(A4)

    pdf = canvas.Canvas(
        str(file_path),
        pagesize=page_size
    )

    width, height = page_size

    # Background
    pdf.setFillColor(HexColor("#f7f5ff"))
    pdf.rect(
        0, 0, width, height,
        fill=1,
        stroke=0
    )

    # Outer border
    pdf.setStrokeColor(HexColor("#6545c5"))
    pdf.setLineWidth(4)
    pdf.rect(
        25, 25,
        width - 50,
        height - 50
    )

    # Inner border
    pdf.setStrokeColor(HexColor("#b9a4ed"))
    pdf.setLineWidth(1)
    pdf.rect(
        34, 34,
        width - 68,
        height - 68
    )

    # Brand
    pdf.setFillColor(HexColor("#6545c5"))
    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawCentredString(
        width / 2,
        height - 75,
        "LEARNIFY"
    )

    # Certificate heading
    pdf.setFillColor(HexColor("#171b35"))
    pdf.setFont("Helvetica-Bold", 29)
    pdf.drawCentredString(
        width / 2,
        height - 125,
        "CERTIFICATE OF COMPLETION"
    )

    pdf.setFont("Helvetica", 15)
    pdf.drawCentredString(
        width / 2,
        height - 165,
        "This certificate is proudly presented to"
    )

    # Student name
    student_name = (
        certificate.student.get_full_name()
        or certificate.student.username
    )

    pdf.setFillColor(HexColor("#6545c5"))
    pdf.setFont("Helvetica-Bold", 27)
    pdf.drawCentredString(
        width / 2,
        height - 210,
        student_name[:60]
    )

    pdf.setFillColor(HexColor("#171b35"))
    pdf.setFont("Helvetica", 15)
    pdf.drawCentredString(
        width / 2,
        height - 255,
        "For successfully completing the course"
    )

    # Course name
    pdf.setFont("Helvetica-Bold", 21)
    pdf.drawCentredString(
        width / 2,
        height - 290,
        certificate.course.title[:65]
    )

    # Issuer
    if certificate.issued_by:

        issuer_name = (
            certificate.issued_by.get_full_name()
            or certificate.issued_by.username
        )

        pdf.setFont("Helvetica", 11)
        pdf.drawCentredString(
            width / 2,
            145,
            f"Issued by: {issuer_name}"
        )

    # Certificate ID
    pdf.setFont("Helvetica", 10)
    pdf.drawCentredString(
        width / 2,
        105,
        f"Certificate ID: {certificate.certificate_id}"
    )

    # Issue date
    pdf.drawCentredString(
        width / 2,
        85,
        f"Issued on: {certificate.issued_at:%d %B %Y}"
    )

    pdf.save()

    return file_path


# =====================================================
# FACULTY / ADMIN CREATE CERTIFICATE
# =====================================================

@role_required("faculty", "admin")
def faculty_create_certificate(request):

    is_admin = (
        request.user.role == "admin"
        or request.user.is_superuser
    )

    # Admin can select any course.
    # Faculty can select only their own courses.
    if is_admin:

        courses = Course.objects.all().order_by("title")

    else:

        courses = Course.objects.filter(
            instructor=request.user
        ).order_by("title")

    if request.method == "POST":

        course_id = request.POST.get("course")
        student_id = request.POST.get("student")

        course = get_object_or_404(
            courses,
            pk=course_id
        )

        student = get_object_or_404(
            User,
            pk=student_id,
            role="student"
        )

        # Confirm enrollment.
        if not Enrollment.objects.filter(
            student=student,
            course=course
        ).exists():

            messages.error(
                request,
                "This student is not enrolled in the selected course."
            )

            return redirect("faculty_create_certificate")

        # Check eligibility again on the server.
        eligibility = check_certificate_eligibility(
            student,
            course
        )

        if not eligibility["eligible"]:

            for reason in eligibility["reasons"]:
                messages.error(request, reason)

            return redirect("faculty_create_certificate")

        # Avoid duplicate certificates.
        try:

            with transaction.atomic():

                certificate, created = Certificate.objects.get_or_create(
                    student=student,
                    course=course,
                    defaults={
                        "issued_by": request.user,
                    }
                )

                # Generate the PDF only when the certificate is new.
                if created:
                    generate_certificate_pdf(certificate)

            if created:

                messages.success(
                    request,
                    f"Certificate successfully issued to "
                    f"{student.get_full_name() or student.username}. "
                    "The PDF has been saved."
                )

            else:

                messages.info(
                    request,
                    "A certificate has already been issued to this student."
                )

        except IntegrityError:

            messages.error(
                request,
                "A certificate already exists for this student and course."
            )

        except OSError:

            messages.error(
                request,
                "The certificate record could not be saved as a PDF. "
                "Check your MEDIA_ROOT folder permissions."
            )

        return redirect("faculty_create_certificate")

    return render(
        request,
        "academy/create_certificate.html",
        {
            "courses": courses,
            "selected_course": None,
            "student_statuses": [],
            "is_admin": is_admin,
        }
    )


# =====================================================
# AJAX: LOAD ENROLLED STUDENTS
# =====================================================

@role_required("faculty", "admin")
@require_GET
def faculty_course_students(request):

    course_id = request.GET.get("course_id")

    if not course_id:
        return JsonResponse({"students": []})

    is_admin = (
        request.user.role == "admin"
        or request.user.is_superuser
    )

    if is_admin:

        courses = Course.objects.all()

    else:

        courses = Course.objects.filter(
            instructor=request.user
        )

    course = get_object_or_404(
        courses,
        pk=course_id
    )

    enrollments = (
        Enrollment.objects
        .filter(course=course)
        .select_related("student")
        .order_by("student__username")
    )

    students = []

    for enrollment in enrollments:

        student = enrollment.student

        eligibility = check_certificate_eligibility(
            student,
            course
        )

        already_issued = Certificate.objects.filter(
            student=student,
            course=course
        ).exists()

        students.append({
            "id": student.id,
            "name": (
                student.get_full_name()
                or student.username
            ),
            "email": student.email,
            "eligible": eligibility["eligible"],
            "reasons": eligibility["reasons"],
            "already_issued": already_issued,
        })

    return JsonResponse({
        "students": students
    })


# =====================================================
# STUDENT CERTIFICATES
# =====================================================

@role_required("student")
def certificates(request):

    student_certificates = Certificate.objects.filter(
        student=request.user
    ).select_related(
        "course",
        "issued_by"
    )

    return render(
        request,
        "academy/certificates.html",
        {
            "certificates": student_certificates,
        }
    )


# =====================================================
# DOWNLOAD CERTIFICATE PDF
# =====================================================

@role_required("student")
def download_certificate(request, certificate_id):

    certificate = get_object_or_404(
        Certificate.objects.select_related(
            "student",
            "course",
            "issued_by"
        ),
        pk=certificate_id,
        student=request.user
    )

    certificate_folder = (
        Path(settings.MEDIA_ROOT) / "certificates"
    )

    file_name = (
        f"Learnify_Certificate_{certificate.certificate_id}.pdf"
    )

    file_path = certificate_folder / file_name

    # Re-create the PDF if the saved file is missing.
    if not file_path.exists():

        try:
            file_path = generate_certificate_pdf(certificate)

        except OSError:

            return HttpResponseForbidden(
                "The certificate PDF could not be generated."
            )

    return FileResponse(
        open(file_path, "rb"),
        as_attachment=True,
        filename=file_name,
        content_type="application/pdf"
    )


# =====================================================
# PROFILE
# =====================================================

@role_required("student", "faculty")
def profile(request):

    return render(
        request,
        "academy/profile.html"
    )


# =====================================================
# FACULTY DASHBOARD
# =====================================================

@role_required("faculty")
def faculty_dashboard(request):

    courses = Course.objects.filter(
        instructor=request.user
    )

    course_ids = courses.values_list("id", flat=True)

    return render(
        request,
        "academy/faculty_dashboard.html",
        {
            "courses": courses,
            "total_courses": courses.count(),

            "total_students": Enrollment.objects.filter(
                course__in=course_ids
            ).values("student").distinct().count(),

            "total_lessons": Lesson.objects.filter(
                course__in=course_ids
            ).count(),

            "total_assessments": (
                Quiz.objects.filter(course__in=course_ids).count()
                + CodingAssessment.objects.filter(
                    course__in=course_ids
                ).count()
            ),
        }
    )


# =====================================================
# FACULTY COURSE MANAGEMENT
# =====================================================

@role_required("faculty")
def course_management(request):

    courses = Course.objects.filter(
        instructor=request.user
    )

    return render(
        request,
        "academy/course_management.html",
        {
            "courses": courses,
        }
    )


# =====================================================
# ADD COURSE
# =====================================================

@role_required("faculty")
def add_course(request):

    if request.method == "POST":

        form = CourseForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            course = form.save(commit=False)
            course.instructor = request.user
            course.save()

            messages.success(
                request,
                "Course created successfully."
            )

            return redirect("course_management")

    else:
        form = CourseForm()

    return render(
        request,
        "academy/add_course.html",
        {
            "form": form,
        }
    )


# =====================================================
# ADD LESSON
# =====================================================

@role_required("faculty")
def add_lesson(request, slug):

    course = get_object_or_404(
        Course,
        slug=slug,
        instructor=request.user
    )

    if request.method == "POST":

        form = LessonForm(request.POST)

        if form.is_valid():

            lesson = form.save(commit=False)
            lesson.course = course
            lesson.save()

            messages.success(
                request,
                "Lesson added successfully."
            )

            return redirect("course_management")

    else:
        form = LessonForm()

    return render(
        request,
        "academy/add_lesson.html",
        {
            "form": form,
            "course": course,
        }
    )


# =====================================================
# ADD STUDY MATERIAL
# =====================================================

@role_required("faculty")
def add_material(request, slug):

    course = get_object_or_404(
        Course,
        slug=slug,
        instructor=request.user
    )

    if request.method == "POST":

        form = StudyMaterialForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            material = form.save(commit=False)
            material.course = course
            material.save()

            messages.success(
                request,
                "Study material uploaded successfully."
            )

            return redirect("course_management")

    else:
        form = StudyMaterialForm()

    return render(
        request,
        "academy/add_material.html",
        {
            "form": form,
            "course": course,
        }
    )


# =====================================================
# ADD QUIZ
# =====================================================

@role_required("faculty")
def add_quiz(request, slug):

    course = get_object_or_404(
        Course,
        slug=slug,
        instructor=request.user
    )

    if request.method == "POST":

        form = QuizForm(request.POST)

        if form.is_valid():

            question_texts = request.POST.getlist("question_text[]")
            option_as = request.POST.getlist("option_a[]")
            option_bs = request.POST.getlist("option_b[]")
            option_cs = request.POST.getlist("option_c[]")
            option_ds = request.POST.getlist("option_d[]")
            correct_options = request.POST.getlist("correct_option[]")

            lengths = {
                len(question_texts),
                len(option_as),
                len(option_bs),
                len(option_cs),
                len(option_ds),
                len(correct_options),
            }

            if len(lengths) != 1 or not question_texts:

                messages.error(
                    request,
                    "Please provide complete question details."
                )

                return redirect(
                    "add_quiz",
                    slug=course.slug
                )

            try:

                with transaction.atomic():

                    quiz = form.save(commit=False)
                    quiz.course = course
                    quiz.save()

                    for values in zip(
                        question_texts,
                        option_as,
                        option_bs,
                        option_cs,
                        option_ds,
                        correct_options,
                    ):

                        text, a, b, c, d, correct = values

                        if (
                            not all(value.strip() for value in values)
                            or correct not in ("A", "B", "C", "D")
                        ):

                            raise ValueError(
                                "Invalid question information."
                            )

                        Question.objects.create(
                            quiz=quiz,
                            question_text=text.strip(),
                            option_a=a.strip(),
                            option_b=b.strip(),
                            option_c=c.strip(),
                            option_d=d.strip(),
                            correct_option=correct,
                        )

                messages.success(
                    request,
                    "Quiz created successfully."
                )

                return redirect("course_management")

            except ValueError as error:

                messages.error(
                    request,
                    str(error)
                )

    else:
        form = QuizForm()

    return render(
        request,
        "academy/add_quiz.html",
        {
            "form": form,
            "course": course,
        }
    )


# =====================================================
# ADD CODING ASSESSMENT
# =====================================================

@role_required("faculty")
def add_coding_assessment(request, slug):

    course = get_object_or_404(
        Course,
        slug=slug,
        instructor=request.user
    )

    if request.method == "POST":

        form = CodingAssessmentForm(request.POST)

        if form.is_valid():

            assessment = form.save(commit=False)
            assessment.course = course
            assessment.save()

            messages.success(
                request,
                "Coding assessment created successfully."
            )

            return redirect("course_management")

    else:
        form = CodingAssessmentForm()

    return render(
        request,
        "academy/add_coding_assessment.html",
        {
            "form": form,
            "course": course,
        }
    )


# =====================================================
# ADMIN DASHBOARD
# =====================================================

@role_required("admin")
def admin_dashboard(request):

    pending_faculty_list = User.objects.filter(
        role="faculty",
        is_approved=False
    ).order_by("date_joined")

    recent_users = User.objects.order_by("-date_joined")[:5]

    recent_courses = Course.objects.select_related(
        "instructor"
    ).order_by("-created_at")[:5]

    context = {
        "total_users": User.objects.count(),

        "total_students": User.objects.filter(
            role="student"
        ).count(),

        "total_faculty": User.objects.filter(
            role="faculty"
        ).count(),

        "total_courses": Course.objects.count(),

        "published_courses": Course.objects.filter(
            is_published=True
        ).count(),

        "pending_faculty": pending_faculty_list.count(),

        "pending_faculty_list": pending_faculty_list,

        "recent_users": recent_users,

        "recent_courses": recent_courses,

        "total_certificates": Certificate.objects.count(),
    }

    return render(
        request,
        "academy/admin_dashboard.html",
        context
    )


# =====================================================
# APPROVE FACULTY
# =====================================================

@role_required("admin")
@require_POST
def approve_faculty(request, faculty_id):

    faculty = get_object_or_404(
        User,
        pk=faculty_id,
        role="faculty"
    )

    faculty.is_approved = True

    faculty.save(
        update_fields=["is_approved"]
    )

    messages.success(
        request,
        f"{faculty.username} has been approved."
    )

    return redirect("admin_dashboard")


# =====================================================
# REJECT FACULTY
# =====================================================

@role_required("admin")
@require_POST
def reject_faculty(request, faculty_id):

    faculty = get_object_or_404(
        User,
        pk=faculty_id,
        role="faculty"
    )

    faculty.is_active = False

    faculty.save(
        update_fields=["is_active"]
    )

    messages.success(
        request,
        f"{faculty.username}'s account has been deactivated."
    )

    return redirect("admin_dashboard")
