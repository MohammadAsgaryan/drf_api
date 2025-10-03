from rest_framework import serializers
from .models import Post
from django.contrib.auth.models import User


class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'created']
        read_only_fields = ['created']


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('username', 'password', 'email', 'first_name', 'last_name')
        extra_kwargs = {
            'password': {'write_only': True}
        }
        
    
    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("این نام کاربری قبلاً ثبت شده است.")
        return value

    
    def validate_password(self, value):
        if len(value) < 6:
            raise serializers.ValidationError("رمز عبور باید حداقل ۶ کاراکتر باشد.")
        return value

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)
