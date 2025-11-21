from django.db import models

# Create your models here.

from django.db import models


class TodoList(models.Model):
    title=models.CharField(max_length=30)
    description=models.TextField()
    due_date=models.DateField(null=True)
    start_date=models.DateField(auto_now=True)
    is_complete=models.BooleanField(default=False)


