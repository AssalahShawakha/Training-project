from pro.models import Status
from pro.serializers.StatusSerializer import StatusSerializer
from pro.views.views import BaseViewSet

class StatusViewSet(BaseViewSet):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer
