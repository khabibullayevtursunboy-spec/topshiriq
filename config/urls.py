
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('course_list') if request.user.is_authenticated else redirect('login'), name='home'),
    path('accounts/', include('accounts.urls')),
    path('courses/', include('courses.urls')),
]