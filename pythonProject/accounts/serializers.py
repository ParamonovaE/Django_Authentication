from rest_framework import serializers
from .models import User
from django.contrib.auth import authenticate
from django.utils import timezone
import jwt
from django.conf import settings

class RegisterSerializer(serializers.Serializer):
    last_name = serializers.CharField(max_length=150)
    first_name = serializers.CharField(max_length=150)
    middle_name = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    password_repeat = serializers.CharField(write_only=True)

    def validate(self, attrs):
        if attrs['password'] != attrs['password_repeat']:
            raise serializers.ValidationError("Пароли не совпадают")
        return attrs

    def create(self, validated_data):
        validated_data.pop('password_repeat')
        password = validated_data.pop('password')

        user = User.objects.create_user(
            password=password,
            **validated_data
        )
        return user

def generate_token(user):
    payload = {
        'user_id': user.id,
        'email': user.email,
        'exp': timezone.now() + timezone.timedelta(hours=24)
    }

    token = jwt.encode(payload, settings.SECRET_KEY, algorithm='HS256')
    return token

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')

        user = authenticate(username=email, password=password)

        if not user:
            raise serializers.ValidationError("Неверный email или пароль.")

        if not user.is_active:
            raise serializers.ValidationError("Аккаунт деактивирован.")

        attrs['user'] = user
        return attrs

    def create(self, validated_data):
        user = validated_data['user']
        token = generate_token(user)
        return {
            "token": token,
            "user_id": user.id,
            "email": user.email
        }

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id',
            'email',
            'first_name',
            'last_name',
            'middle_name',
        ]
        read_only_fields = ['id', 'email']
