
from django.db import models


class Student(models.Model):
    full_name = models.CharField(max_length=100)
    grade = models.CharField(max_length=20)
    field_of_study = models.CharField(max_length=50)

    def __str__(self):
        return self.full_name


class Exam(models.Model):
    title = models.CharField(max_length=100)
    exam_date = models.DateField(null=True, blank=True)
    duration = models.PositiveIntegerField(default=90)

    students = models.ManyToManyField(
        Student,
        related_name="exams"
    )

    def __str__(self):
        return self.title


class Constraint(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
