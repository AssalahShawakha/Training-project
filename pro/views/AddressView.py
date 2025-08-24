from pro.models import Address
from pro.serializers.AddressSerializer import AddressSerializer
from pro.views.views import BaseViewSet

class AddressViewSet(BaseViewSet):
    queryset = Address.objects.all()
    serializer_class = AddressSerializer