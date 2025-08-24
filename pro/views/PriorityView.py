from pro.models import Priority
from pro.serializers.PrioritySerializer import PrioritySerializer
from pro.views.views import BaseViewSet

class PriorityViewSet(BaseViewSet):
    queryset = Priority.objects.all()
    serializer_class = PrioritySerializer