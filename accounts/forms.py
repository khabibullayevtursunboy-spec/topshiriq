from django.contrib.auth.forms import UserCreationForm
from . models import CustomUser

class RegisterForm(UserCreationForm):
    class Meta:
        model=CustomUser
        fields=['email', 'username', 'first_name','last_name','phone_number', 'password1','password2']
