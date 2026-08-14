from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import *
from .forms import *




def DashboardPage(request):
    if request.user.is_authenticated and request.user.user == 'Recruiter':
        recruiter = RecruiterModel.objects.get(recruiter = request.user)
        jobs = JobPostModel.objects.filter(recruiter=recruiter)
    else:
        jobs = JobPostModel.objects.all()

    cont={
        'jobs':jobs,
        'title':'Job Portal'
    }
        
    return render(request, 'pages/dashboard.html', cont)





def RegisterPage(request):
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'User Created Successfully')
        return redirect('login')
    elif request.method == 'POST':
        messages.error(request, 'User Created Failed. Try Again')

    cont={
        'form':form,
        'title':'User Creation Form',
        'btn':'Create'
    }
    return render(request, 'pages/baseForm.html', cont)




def LoginPage(request):
    form = LoginForm(request, request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)
        messages.success(request, 'User Login Successfully')
        if request.user.user == 'recruiter':
            return redirect('recruiter')
        else:
            return redirect('seeker')
    elif request.method == 'POST':
        messages.error(request, 'User Login Failed. Try Again')

    cont={
        'form':form,
        'title':'User Login Form',
        'btn':'Login'
    }
    return render(request, 'pages/baseForm.html', cont)


def LogoutPage(request):
    logout(request)
    messages.warning(request, 'U R Logged OUT')
    return redirect('dashboard')


def passchangePage(request):
    form = passchangeForm(request.user, request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        update_session_auth_hash(request, user)
        messages.success(request, 'Password change Successfully')
        
        return redirect('dashboard')
    elif request.method == 'POST':
        messages.error(request, 'password change Failed. Try Again')

    cont={
        'form':form,
        'title':'Password Change Form',
        'btn':'Change'
    }
    return render(request, 'pages/baseForm.html', cont)



def RecruiterPage(request):
    recruiter,_ = RecruiterModel.objects.get_or_create(recruiter = request.user)
    form = RecruiterForm(request.POST or None, instance =recruiter)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Profile Updated Successfully')
        return redirect('dashboard')
    elif request.method == 'POST':
        messages.error(request, 'Profile Updated Failed. Try Again')

    cont={
        'form':form,
        'title':'Profile Updated Form',
        'btn':'Update'
    }
    return render(request, 'pages/baseForm.html', cont)



def JobSeekerPage(request):
    seeker,_ = JobSeekerModel.objects.get_or_create(seeker = request.user)
    form = JobseekerForm(request.POST or None, request.FILES or None, instance =seeker)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Profile Updated Successfully')
        return redirect('dashboard')
    elif request.method == 'POST':
        messages.error(request, 'Profile Updated Failed. Try Again')

    cont={
        'form':form,
        'title':'Profile Updated Form',
        'btn':'Update'
    }
    return render(request, 'pages/baseForm.html', cont)





def SkillPage(request):
    form = SkillForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        data=form.save(commit=False)

        skill_exist = SkillModel.objects.filter(name__iexact = data.name).exists()
        if skill_exist:
            messages.error(request, 'Skill Already Exists. Try Again')
        else:
            data.save()
            messages.success(request, 'Skill Added Successfully')
            return redirect('skill')
    elif request.method == 'POST':
        messages.error(request, 'Skill Add Failed. Try Again')

    cont={
        'form':form,
        'title':'Skill Add Form',
        'btn':'Add'
    }
    return render(request, 'pages/baseForm.html', cont)








def JobPostPage(request):
    recruiter=RecruiterModel.objects.filter(recruiter = request.user).first()
    if not recruiter:
        messages.error(request, 'Profile Updated First.')
        return redirect('recruiter')
    form = JobPostForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        job=form.save(commit=False)
        job.recruiter = recruiter
        job.save()
        form.save_m2m()
        messages.success(request, 'Job Posted Successfully')
        return redirect('dashboard')
    elif request.method == 'POST':
        messages.error(request, 'Job Posted Failed. Try Again')

    cont={
        'form':form,
        'title':'Job Post Form',
        'btn':'Post'
    }
    return render(request, 'pages/baseForm.html', cont)



def applyactionPage(request, id):
    applied_job = get_object_or_404(JobPostModel, id=id)

    seeker= JobSeekerModel.objects.filter(seeker=request.user).first()

    if not seeker:
        messages.error(request, 'Update your Profile First')
        return redirect('seeker')
    job_exist = ApplyModel.objects.filter(seeker=seeker, job=applied_job).exists()

    if job_exist:
        messages.error(request, 'You Have ALready Applied in this Job')
        
    else:
        ApplyModel.objects.create(
            seeker=seeker,
            job=applied_job,
            status = 'Pending'
        )
        messages.success(request, 'Applied Successfully')
    return redirect('applied')


def AppliedJobPage(request):
    jobs = ApplyModel.objects.none()
    if request.user.user == 'recruiter':
        try:
            recruiter = RecruiterModel.objects.get(recruiter= request.user)
            jobs= ApplyModel.objects.filter(job__recruiter = recruiter)
        except RecruiterModel.DoesNotExist:
            messages.error(request, 'Update your profile first')
            
    elif request.user.user == 'jobseeker':
        try:
            seeker = JobSeekerModel.objects.get(seeker= request.user)
            jobs= ApplyModel.objects.filter(seeker = seeker)
        except JobSeekerModel.DoesNotExist:
            messages.error(request, 'Update your profile first')
            
    else:
        messages.error(request, 'Invalid User Role!')

    cont={
        'jobs':jobs,
        'title': 'Applied Job'
    }
    return render(request, 'pages/appliedjob.html', cont)





def MyJobPage(request):
    seeker = JobSeekerModel.objects.get(seeker=request.user)
    if seeker:
        skill = seeker.skill.all()
        jobs = JobPostModel.objects.filter(skill__in=skill).distinct()
    cont ={
        'jobs': jobs,
        'title': 'Related Job'
    }
    return render(request, 'pages/myjob.html', cont)



def RejectPage(request,id):
    job = ApplyModel.objects.get(id=id)
    job.status = 'Rejected'
    job.save()
    return redirect('applied')



def ShortListPage(request,id):
    job = ApplyModel.objects.get(id=id)
    job.status = 'Short Listed'
    job.save()
    return redirect('applied')







# Create your views here.
