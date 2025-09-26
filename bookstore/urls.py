from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

# Redirect root to API
def redirect_to_api(request):
    return redirect('/api/')

urlpatterns = [
    path('', redirect_to_api),
    path('admin/', admin.site.urls),
    path('api/', include('books.urls')),
]
