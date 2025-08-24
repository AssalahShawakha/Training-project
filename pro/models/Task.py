from django.db import models
from pro.models.User import User

class Priority(models.Model):
    value = models.CharField(max_length=50)

    def __str__(self):
        return self.value

class Status(models.Model):
    value = models.CharField(max_length=50)

    def __str__(self):
        return self.value


class Task(models.Model):
    title = models.CharField(max_length=202)
    description = models.TextField()
    due_date = models.DateField()
    created_date = models.DateField()
    priority = models.ForeignKey(Priority, on_delete=models.CASCADE)
    status = models.ForeignKey(Status, on_delete=models.CASCADE)
    assigned_to = models.ManyToManyField(User)

    def __str__(self):
        return self.title
    

