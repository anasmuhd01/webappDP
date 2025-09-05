from django.contrib.auth.models import User
from rest_framework import Serializers

class UserSerializer(Serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "password"]
        extra_kwargs = {"password": {"write_only":True}}

        def create(self, validate_data):
            user = User.objects.create_user(**validate_data)
            return user



