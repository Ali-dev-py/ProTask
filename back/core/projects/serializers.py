from rest_framework import serializers
from .models import Project, Task


class ProjectSerializer(serializers.Serializer):
    class Meta:
        model = Project
        fields = '__all__'


class TaskSerializer(serializers.Serializer):
    class Meta:
        model = Task
        fields = '__all__'