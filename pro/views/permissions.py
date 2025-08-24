from rest_framework.permissions import BasePermission

from pro.models.User import User
from pro.models.Task import Task

class IsManagerOrReadOwnProfile(BasePermission):
    def has_permission(self, request, view):
        print(view.action)
        if request.user.role.type == 'manager':
            print(request.user.role.type)
            return True
        
        if request.user.role.type == 'employee':
            # update -> Full edit , retrieve -> View own profile
            return view.action in ['list','retrieve', 'update', 'partial_update'] 
        return False

    def has_object_permission(self, request, view, obj):
        if request.user.role.type == 'manager':
            if 'password' in request.data:
                return False
            return True
        
        if request.user.role.type == 'employee':
            # لمعرفة من user الذي ساجري عليه التعديلات 
            if isinstance(obj, User):  
                return obj == request.user
    
            if isinstance(obj, Task):
                if request.user in obj.assigned_to.all():
                    if request.method in ['GET']:
                        return True
                    
                    if request.method in ['PUT', 'PATCH']:
                        allowed_fields = {'status'}
                        request_fields = set(request.data)
                        return request_fields
        return False