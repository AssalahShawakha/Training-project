from django.shortcuts import render
from django.contrib.auth import authenticate,login
from rest_framework.response import Response
from rest_framework import status
from pro.views.views import NoAuthenticatedAPI
from rest_framework.authtoken.models import Token

class LoginPageView(NoAuthenticatedAPI):
    def post(self,request,format=None):
        # 
        data=self.request.data
        username = data['username']
        password = data['password']
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            token = Token.objects.get(user=user)
            return Response({"username": user.username , "Token": token.key},
             status=status.HTTP_200_OK)
        else:
            return Response({"message": "Username or password is incorrect"}, status=status.HTTP_401_UNAUTHORIZED)
