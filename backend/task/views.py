from rest_framework.views import APIView, Response
from .models import Task
from rest_framework import generics
from . import serializers
from rest_framework.permissions import IsAuthenticated


class TasksListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = serializers.TaskSerializer

    def get_queryset(self):
        return self.request.user.tasks
