
from django.urls import path
from django.contrib.auth import views as auth_views

from . import views


urlpatterns = [

    # =================================================
    # PUBLIC PAGES
    # =================================================

    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("features/", views.features, name="features"),
    path("courses/", views.course_list, name="courses"),

    path(
        "course/<slug:slug>/",
        views.course_details,
        name="course_details",
    ),

    # =================================================
    # AUTHENTICATION
    # =================================================

    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("dashboard/", views.dashboard_redirect, name="dashboard"),

    path(
        "pending-approval/",
        views.pending_approval,
        name="pending_approval",
    ),

    # =================================================
    # PASSWORD RESET
    # =================================================

    path(
        "forgot-password/",
        auth_views.PasswordResetView.as_view(
            template_name="academy/forgot_password.html",
            email_template_name="academy/password_reset_email.html",
            subject_template_name="academy/password_reset_subject.txt",
            success_url="/password-reset-sent/",
        ),
        name="forgot_password",
    ),

    path(
        "password-reset-sent/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="academy/password_reset_done.html"
        ),
        name="password_reset_done",
    ),

    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="academy/reset_password.html",
            success_url="/password-reset-complete/",
        ),
        name="password_reset_confirm",
    ),

    path(
        "password-reset-complete/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="academy/password_reset_complete.html"
        ),
        name="password_reset_complete",
    ),

    # =================================================
    # STUDENT
    # =================================================

    path(
        "student-dashboard/",
        views.student_dashboard,
        name="student_dashboard",
    ),

    path(
        "enroll/<slug:slug>/",
        views.enroll_course,
        name="enroll_course",
    ),

    path(
        "learn/<slug:slug>/",
        views.course_learning,
        name="course_learning",
    ),

    path(
        "lesson/<int:lesson_id>/complete/",
        views.complete_lesson,
        name="complete_lesson",
    ),

    path(
        "quiz/<int:quiz_id>/",
        views.take_quiz,
        name="quiz",
    ),

    path(
        "coding-assessment/<int:assessment_id>/",
        views.coding_assessment,
        name="coding_assessment",
    ),

    path(
        "student/coding-results/",
        views.student_coding_results,
        name="student_coding_results",
    ),

    # =================================================
    # STUDENT CERTIFICATES
    # =================================================

    path(
        "certificates/",
        views.certificates,
        name="certificates",
    ),

    path(
        "certificates/download/<int:certificate_id>/",
        views.download_certificate,
        name="download_certificate",
    ),

    # =================================================
    # PROFILE
    # =================================================

    path("profile/", views.profile, name="profile"),

    # =================================================
    # FACULTY DASHBOARD
    # =================================================

    path(
        "faculty-dashboard/",
        views.faculty_dashboard,
        name="faculty_dashboard",
    ),

    path(
        "faculty/courses/",
        views.course_management,
        name="course_management",
    ),

    path(
        "faculty/add-course/",
        views.add_course,
        name="add_course",
    ),

    path(
        "faculty/course/<slug:slug>/add-lesson/",
        views.add_lesson,
        name="add_lesson",
    ),

    path(
        "faculty/course/<slug:slug>/add-material/",
        views.add_material,
        name="add_material",
    ),

    path(
        "faculty/course/<slug:slug>/add-quiz/",
        views.add_quiz,
        name="add_quiz",
    ),

    path(
        "faculty/course/<slug:slug>/add-coding-assessment/",
        views.add_coding_assessment,
        name="add_coding_assessment",
    ),

    # =================================================
    # FACULTY CODING SUBMISSIONS
    # =================================================

    path(
        "faculty/coding-submissions/",
        views.faculty_coding_submissions,
        name="faculty_coding_submissions",
    ),

    path(
        "faculty/evaluate-coding/<int:submission_id>/",
        views.evaluate_coding_submission,
        name="evaluate_coding_submission",
    ),

    # =================================================
    # FACULTY CERTIFICATES
    # =================================================

    path(
        "faculty/create-certificate/",
        views.faculty_create_certificate,
        name="faculty_create_certificate",
    ),

    path(
        "faculty/course-students/",
        views.faculty_course_students,
        name="faculty_course_students",
    ),

    # =================================================
    # ADMIN
    # =================================================

    path(
        "admin-dashboard/",
        views.admin_dashboard,
        name="admin_dashboard",
    ),

    path(
        "admin-dashboard/approve/<int:faculty_id>/",
        views.approve_faculty,
        name="approve_faculty",
    ),

    path(
        "admin-dashboard/reject/<int:faculty_id>/",
        views.reject_faculty,
        name="reject_faculty",
    ),

]
