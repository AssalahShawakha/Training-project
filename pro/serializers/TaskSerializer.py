from rest_framework import serializers
from pro.models.Task import Task
from pro.models.User import User
from pro.serializers.UserSerializer import UserSerializer

class TaskSerializer(serializers.ModelSerializer):
    # assigned_to = UserSerializer(many=True)
    # للاضافة 
    assigned_to = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=User.objects.all(),
        write_only=True
    )
    # للقراءة عند ترجيع tasks 
    assigned_to_details = UserSerializer(source="assigned_to", many=True, read_only=True)

    class Meta:
        model = Task
        fields = '__all__'
