from django.contrib import admin
from django.urls import path,include
from configapp.views import aboutapp
from configapp2.views import app2
from configapp3.views import app3
urlpatterns = [
    path('admin/', admin.site.urls),
    path("aboutapp",aboutapp),
    path("app2",app2),
    path("app3",app3)
]
