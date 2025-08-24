from django.shortcuts import render
from pro.models.Task import Task
from pro.serializers.TaskSerializer import TaskSerializer
from pro.views.views import BaseViewSet
from pro.views.permissions import IsManagerOrReadOwnProfile


class TaskViewSet(BaseViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsManagerOrReadOwnProfile]

# حتى لا يستطيع user القيام بجميع المهام
    def get_queryset(self):
        user = self.request.user
        if user.role.type == 'manager':
            return Task.objects.all()
        if user.role.type == 'employee':
            return Task.objects.filter(assigned_to__in=[user])


