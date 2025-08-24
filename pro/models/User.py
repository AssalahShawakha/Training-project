from django.contrib.auth.models import AbstractBaseUser , PermissionsMixin, UserManager,BaseUserManager
from django.db import models
from django.utils import timezone

class Address(models.Model):
    city = models.CharField(max_length=100)
    street = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.city}, {self.street}"
    
class Role(models.Model):
    type = models.CharField(max_length=50)

    def __str__(self):
        return self.type
    
class CustomUserManager(BaseUserManager):
    def _create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError("you have not provided a valid email address")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)

        return user

    def create_user(self, email = None, password = None ,**extra_fields):
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        return self._create_user(email,password,**extra_fields)

    def create_superuser(self, email = None, password = None ,**extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self._create_user(email,password,**extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128) 
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15,null=True, blank=True)
    role = models.ForeignKey(Role, on_delete=models.CASCADE,null=True)
    Address = models.ForeignKey(Address, on_delete=models.SET_NULL, null=True)
    username = models.CharField(max_length=128,unique=True) 
    is_active = models.BooleanField(default=True)
    is_superuser = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)

    datejoined = models.DateTimeField (default=timezone.now)
    last_login = models.DateTimeField(blank=True, null=True)
    objects = CustomUserManager()

    USERNAME_FIELD = 'username' 
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'

    def get_full_name(self):
        return self.name

    def get_short_name(self):
        return self.name or self.email.split('@')[0]

