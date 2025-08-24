from django.urls import path, include
from rest_framework.routers import DefaultRouter
from pro.views.TaskView import TaskViewSet
from pro.views.UserView import UserViewSet
from pro.views.login import LoginPageView
from pro.views.PriorityView import PriorityViewSet
from pro.views.StatusView import StatusViewSet
from pro.views.RoleView import RoleViewSet
from pro.views.AddressView import AddressViewSet
from pro.views.logout import LogoutView


router = DefaultRouter()
router.register(r'tasks', TaskViewSet)
router.register(r'users', UserViewSet)
router.register(r'priorities', PriorityViewSet)
router.register(r'status', StatusViewSet)
router.register(r'role', RoleViewSet)
router.register(r'address', AddressViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('api/login/', LoginPageView.as_view()),
    path('api/logout/', LogoutView.as_view())
]