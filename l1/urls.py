from django.contrib import admin
from django.urls import path
from myapp.views import sum
urlpatterns = [
    path('admin/', admin.site.urls),
    path('san/<str:num1>/<str:num2>',sum)
]