
from django.contrib import admin
from django.urls import path, include
from todo import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.todo_list, name="todo_list"),
    path("add/", views.todo_create, name="todo_create"),
    path("edit/<int:pk>/", views.todo_update, name="todo_update"),
    path("delete/<int:pk>/", views.todo_delete, name="todo_delete"),
    path("toggle/<int:pk>/", views.toggle_todo, name="toggle_todo"),
    path("accounts/", include("django.contrib.auth.urls")),
]
