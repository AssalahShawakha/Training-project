from pro.models import Role
from pro.serializers.RoleSerializer import RoleSerializer
from pro.views.views import BaseViewSet

class RoleViewSet(BaseViewSet):
    serializer_class = RoleSerializer
    queryset = Role.objects.all()
