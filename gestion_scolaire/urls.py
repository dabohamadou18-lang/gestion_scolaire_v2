from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from users.views import home
from security.views import full_logout

urlpatterns = [
    path("private-access/", include("security.urls")),
    path("login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("admin/logout/", full_logout, name="logout"),
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("users/", include("users.urls")),
    path("", include("academics.urls")),
]
