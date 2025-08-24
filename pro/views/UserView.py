from pro.models.User import User
from pro.serializers.UserSerializer import UserSerializer
from pro.views.views import BaseViewSet
from pro.views.permissions import IsManagerOrReadOwnProfile
    
class UserViewSet(BaseViewSet):
    serializer_class = UserSerializer #Converts user data to/from JSON.
    queryset = User.objects.all() #all -> list,retrieve,...
    permission_classes = [IsManagerOrReadOwnProfile]

    def get_serializer_context(self):
        context = super().get_serializer_context() # يضيف على parent class معلومات لتمريرها الى serializer
        context.update({"request": self.request}) # لمعرفة من المستخدم الحالي 
        return context
    