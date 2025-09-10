from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import User

class Institute(models.Model):
    login =models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    type = models.CharField(max_length=100) 
    place = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)
    email = models.EmailField()

class CareerGuidance(models.Model):
    login =models.OneToOneField(User, on_delete=models.CASCADE)
    team_name = models.CharField(max_length=200)
    office_place = models.CharField(max_length=100)
    land_mark = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    status = models.CharField(max_length=20, default='pending')

class Course(models.Model):
    institute = models.ForeignKey(Institute, on_delete=models.CASCADE)
    course_name = models.CharField(max_length=200)
    description = models.TextField()

class Student(models.Model):
    login =models.OneToOneField(User, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    house_name = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    email = models.EmailField()

class Vacancy(models.Model):
    career_guidance = models.ForeignKey(CareerGuidance, on_delete=models.CASCADE)
    company_name = models.CharField(max_length=200)
    post = models.CharField(max_length=100)
    vacancy_count = models.PositiveIntegerField()
    date_time = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20) 

class JobApplication(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE)
    date_time = models.DateTimeField(auto_now_add=True)

class Rating(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    career_guidance = models.ForeignKey(CareerGuidance, on_delete=models.CASCADE)
    rate = models.IntegerField()
    review = models.TextField()
    date_time = models.DateTimeField(auto_now_add=True)

class Seminar(models.Model):
    career_guidance = models.ForeignKey(CareerGuidance, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    venue = models.CharField(max_length=200)
    event_date_time = models.DateTimeField()
    date_time = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20)

class SeminarRequest(models.Model):
    seminar = models.ForeignKey(Seminar, on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, default='pending')
    date_time = models.DateTimeField(auto_now_add=True)

class Chat(models.Model):
    sender_id = models.IntegerField()
    sender_type = models.CharField(max_length=20)
    receiver_id = models.IntegerField()
    receiver_type = models.CharField(max_length=20)
    message = models.TextField()
    date_time = models.DateTimeField(auto_now_add=True)