from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Teacher(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.full_name


class Student(models.Model):
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    courses = models.ManyToManyField(Course,related_name='students')

    def __str__(self):
        return self.full_name


class Group(models.Model):
    name = models.CharField(max_length=50)
    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name='courses')
    teacher = models.ForeignKey(Teacher,on_delete=models.CASCADE,related_name='teachers')
    students = models.ManyToManyField(Student,related_name='students')

    def __str__(self):
        return f"{self.name} ({self.course.name})"



