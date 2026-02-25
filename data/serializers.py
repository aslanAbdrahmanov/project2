from django.contrib.admindocs.views import user_has_model_view_permission
from rest_framework import serializers
from .models import User
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('__all__')




class CreateUserSerializers(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('name', 'age')


class UpdateUserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = '__all__'