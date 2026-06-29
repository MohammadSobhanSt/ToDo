from django.db import models
from django.utils import timezone
from accounts.models import CustomUser
from autoslug.fields import AutoSlugField


class Task(models.Model):
    author = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="tasks")
    title = models.CharField(max_length=250)
    slug = AutoSlugField(populate_from='title', unique=True, always_update=True)
    description = models.TextField()
    is_done = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    start_at = models.DateTimeField(default=timezone.now())
    deadline = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.title