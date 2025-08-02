# config/urls.py

from django.contrib import admin
from django.urls import path, include   # ✅ ye line zaroori hai
from django.http import JsonResponse    # ✅ welcome view ke liye

def welcome(request):
    return JsonResponse({"message": "Welcome to the Credit Approval API 🚀"})

urlpatterns = [
    path('', welcome),
    path('admin/', admin.site.urls),
    path('api/', include('loans.urls')),
]
