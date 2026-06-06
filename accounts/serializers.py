from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework import serializers
from rest_framework.exceptions import ValidationError



class SignUpSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only = True, required = True)
    confirm_password = serializers.CharField(write_only = True, required  = True)
    
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'confirm_password']
        
        
    def validate(self, attrs):
        password = attrs.get("password")
        confirm_password = attrs.get("confirm_password")
        
        if len(password) < 8:
            raise ValidationError({
                "message": "Parol kamida 8 ta belgidan iborat bo'lishi kerak!"
            })
        
        
        if password != confirm_password:
            raise ValidationError({
                "message": "Parollar mos emas!"
            })
            
            
        return attrs
    
    
    def validate_username(self, value):
        if len(value) < 5:
            raise ValidationError({
                "message": "username 5 ta belgidan kam bo'lmasligi kerak"
            })
        
            
        return value
    
    
    def validate_email(self, value):
        if len(value) < 6:
            raise ValidationError({
                "message": "Email 6 ta belgidan kam bo'lmasligi kerak"
            })

        if User.objects.filter(email = value).exists():
            raise ValidationError({
                "message": "Bu email allaqachon mavjud!"
            })
            
            
        return value
    
    
    
    
    def create(self, validated_data):
        validated_data.pop("confirm_password")
        user = User.objects.create_user(**validated_data)
        
        
        return user
    
    
    
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField(required = True)
    password = serializers.CharField(required = True)
    
    
    def validate(self, attrs):
        username = attrs.get("username")
        password = attrs.get("password")
        
        user = authenticate(username=username, password=password)
        if not user:
            raise ValidationError(
                {
                "message": "Parol yoki Username xato!"
                }
            )

        attrs["user"] = user
        

        return attrs
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    