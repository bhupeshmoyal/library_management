from rest_framework import serializers
from .models import UserRegistration

class UserRegistrationSerializer(serializers.ModelSerializer):
    password_repeat = serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model = UserRegistration
        fields = ['name', 'email', 'password', 'password_repeat', 'age', 'address', 'mobilenumber']
        extra_kwargs = {
            'password': {'write_only': True},
            'name': {'required': True},
            'email': {'required': True},
            'age': {'required': True},
            'address': {'required': True},
            'mobilenumber': {'required': True},
        }
    
    def validate(self, data):
        # Check if passwords match
        if data['password'] != data['password_repeat']:
            raise serializers.ValidationError({"password": "Passwords do not match!"})
        return data
    
    def create(self, validated_data):
        # Remove password_repeat from validated data
        validated_data.pop('password_repeat')
        # Hash the password (optional but recommended for security)
        # from django.contrib.auth.hashers import make_password
        # validated_data['password'] = make_password(validated_data['password'])
        user = UserRegistration.objects.create(**validated_data)
        return user