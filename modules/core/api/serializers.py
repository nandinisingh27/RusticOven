from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import Dropdown
from django.contrib.auth.models import User


class DropdownSerializer(serializers.ModelSerializer):
    parent = serializers.PrimaryKeyRelatedField(queryset=Dropdown.objects.all(), allow_null=True)

    class Meta:
        model = Dropdown
        fields = ['id', 'value', 'parent', 'created_at', 'updated_at', 'status']


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(username=data.get('username'), password=data.get('password'))
        if not user:
            raise serializers.ValidationError("Invalid credentials")
        data['user'] = user
        return data

