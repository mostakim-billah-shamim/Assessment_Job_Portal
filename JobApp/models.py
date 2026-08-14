from django.db import models
from django.contrib.auth.models import AbstractUser


class UserModel(AbstractUser):
    user_type = [
        ('recruiter','Recruiter'),
        ('jobseeker','Applicant'),
    ]
    user = models.CharField(choices=user_type, max_length=50)

    def __str__(self):
        return self.username



class SkillModel(models.Model):

    name = models.CharField( max_length=50, null=True)

    def __str__(self):
        return self.name



class RecruiterModel(models.Model):
    recruiter = models.OneToOneField(UserModel , on_delete=models.CASCADE)
    name=  models.CharField( max_length=150, null=True)
    company_info=  models.CharField( max_length=150, null=True)
    email=  models.CharField( max_length=150, null=True)
    contact=  models.CharField( max_length=150, null=True)

    def __str__(self):
        return self.name


class JobSeekerModel(models.Model):
    seeker = models.OneToOneField(UserModel , on_delete=models.CASCADE)
    name=  models.CharField( max_length=150, null=True)
    resume=  models.FileField( upload_to='media/Resume', null=True)
    skill=  models.ManyToManyField( SkillModel, blank=True)
    contact=  models.CharField( max_length=150, null=True)

    def __str__(self):
        return self.name




class JobPostModel(models.Model):
    recruiter = models.ForeignKey(RecruiterModel , on_delete=models.CASCADE)
    title=  models.CharField( max_length=150, null=True)
    category=  models.CharField( max_length=150, null=True)
    skill=  models.ManyToManyField( SkillModel, blank=True)
    openings=  models.PositiveIntegerField( null=True)
    description=  models.CharField( max_length=150, null=True, verbose_name='Job Description')
    time = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class ApplyModel(models.Model):
    seeker = models.ForeignKey(JobSeekerModel, on_delete=models.CASCADE)
    job = models.ForeignKey(JobPostModel, on_delete=models.CASCADE)
    status = models.CharField(max_length=120, default='Pending')
    time = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.seeker.name}"
    






# Create your models here.
