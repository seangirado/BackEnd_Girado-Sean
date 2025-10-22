# midtermapi/urls.py
from django.contrib import admin
from django.urls import path, include
from studentapi.views import StudentListCreateAPIView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/students/', StudentListCreateAPIView.as_view(), name='student-list-create'),
]