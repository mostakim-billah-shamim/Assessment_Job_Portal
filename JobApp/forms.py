from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm
from .models import *

class BaseForm(forms.ModelForm):
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i in self.fields.values():
            i.widget.attrs.update({'class':'form-control'})



class RegisterForm(UserCreationForm):
    class Meta:
        model = UserModel
        fields  = ['user', 'username', 'email']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i in self.fields.values():
            i.widget.attrs.update({'class':'form-control'})


class LoginForm(AuthenticationForm):


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i in self.fields.values():
            i.widget.attrs.update({'class':'form-control'})



class passchangeForm(PasswordChangeForm):


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i in self.fields.values():
            i.widget.attrs.update({'class':'form-control'})


class RecruiterForm(BaseForm):
    class Meta:
        model = RecruiterModel
        exclude = ['recruiter']



class JobseekerForm(BaseForm):
    class Meta:
        model = JobSeekerModel
        exclude = ['seeker']



class JobPostForm(BaseForm):
    class Meta:
        model = JobPostModel
        exclude = ['recruiter']



class SkillForm(BaseForm):
    class Meta:
        model = SkillModel
        fields = '__all__'
        

