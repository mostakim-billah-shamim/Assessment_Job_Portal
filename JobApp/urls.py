from django.urls import path
from .views import *

urlpatterns = [
    path('', DashboardPage, name='dashboard'),

    path('register/', RegisterPage, name='register'),
    path('login/', LoginPage, name='login'),
    path('logout/', LogoutPage, name='logout'),
    path('passchange/', passchangePage, name='passchange'),
    
    path('skill/', SkillPage, name='skill'),


    path('recruiter/', RecruiterPage, name='recruiter'),

    path('jobpost/', JobPostPage, name='jobpost'),
    path('applyaction/<int:id>/', applyactionPage, name='applyaction'),
    path('applied/', AppliedJobPage, name='applied'),


    path('seeker/', JobSeekerPage, name='seeker'),
    path('myjob/', MyJobPage, name='myjob'),

    
    path('shortlist/<int:id>/', ShortListPage, name='shortlist'),
    path('reject/<int:id>/', RejectPage, name='reject'),
]