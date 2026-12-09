from django.db import models

class CourseRegistration(models.Model):
    registration_id = models.AutoField(primary_key=True)
    student_name = models.CharField(max_length=100)
    register_number = models.CharField(max_length=20)
    course_name = models.CharField(max_length=100)
    department = models.CharField(max_length=50)
    semester = models.IntegerField()
    email = models.EmailField()

    class Meta:
        db_table = "course_registration"

    def __str__(self):
        return self.student_name
