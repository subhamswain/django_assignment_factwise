from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse   # ✅ add this

def home(request):                     # ✅ add this
    return JsonResponse({"message": "API is running 🚀"})

urlpatterns = [
    path('', home),                   # ✅ THIS FIXES YOUR ERROR
    path('admin/', admin.site.urls),
    path('core_api/', include('planner.core_api.urls')),
]