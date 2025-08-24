from django.contrib import admin

# Register your models here.
from .models import  Task, User, Priority, Status, Role,Address

admin.site.register(Task)
admin.site.register(User)
admin.site.register(Priority)
admin.site.register(Status)
admin.site.register(Role)
admin.site.register(Address)