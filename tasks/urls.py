from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'tasks'

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('about/', views.about, name='about'),
    path('tasks/<int:task_id>/', views.task_detail, name='task_detail'),
    path('request-info/', views.request_info, name="request_info"),
    path('greet/', views.greet, name="greet"),
    path('api/task/', views.task_api, name='task_api'),
    path('api/tasks/', views.tasks_api, name='tasks_api'),
    path('api/dashboard/', views.dashboard_api, name='dashboard_api'),
    path("api/tasks/<int:task_id>/", views.task_api, name="task_api_detail"),

    path("tasks/create/", views.task_create, name="task_create"),
    path("tasks/<int:task_id>/edit/", views.task_update, name="task_update"),
    path("tasks/<int:task_id>/delete/", views.task_delete, name="task_delete"),
    path("tasks/<int:task_id>/toggle/", views.task_toggle, name="task_toggle"),

    path("register/", views.register, name="register"),
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="tasks/login.html"),
        name="login"
    ),
    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="logout"
    )
]

# ===================== Django path converters =====================
# Converter	Matches	                                            Example
# int	    Non-negative integers	                            42
# str	    Non-empty strings without slashes	                python
# slug	    Letters, numbers, hyphens and underscores (ASCII)	fix-login-bug
# uuid	    Formatted UUIDs	                                    550e8400-e29b-41d4-a716-446655440000
# path	    Non-empty strings, including slashes	            documents/report.pdf