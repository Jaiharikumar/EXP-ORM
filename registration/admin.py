from django.contrib import admin
from .models import CourseRegistration

@admin.register(CourseRegistration)
class CourseRegistrationAdmin(admin.ModelAdmin):
    list_display = (
        "registration_id",
        "student_name",
        "register_number",
        "course_name",
        "department",
        "semester",
        "email"
    )
