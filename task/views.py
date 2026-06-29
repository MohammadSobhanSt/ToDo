from django.shortcuts import get_object_or_404, render
from django.views import View
from .models import Task
from django.contrib.auth.mixins import LoginRequiredMixin
from rest_framework import generics
from . import serializers
from rest_framework.permissions import IsAuthenticated


# Default Django views are here
class UserTaskView(LoginRequiredMixin, View):
    template_name = "task/task_list.html"
    
    def get(self, request):
        tasks = Task.objects.filter(author=request.user)
        return render(request, self.template_name, {"tasks":tasks})


# API views starts here
class TasksListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = serializers.TaskSerializer

    def get_queryset(self):
        return self.request.user.tasks