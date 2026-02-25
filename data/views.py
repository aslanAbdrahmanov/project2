from .models import User
from .serializers import UserSerializer, UpdateUserSerializer
from rest_framework import generics

class UserList(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer



class Create_data(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class Update_data(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UpdateUserSerializer