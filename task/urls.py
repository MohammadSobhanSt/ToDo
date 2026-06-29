from django.urls import path
from . import views


app_name = "task" 
urlpatterns = [
    path('api/all/', views.TasksListView.as_view(), name="api-user-tasks"),
    path('all/', views.UserTaskView.as_view(), name="user-tasks"),
]