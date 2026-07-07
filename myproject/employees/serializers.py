from rest_framework import serializers
from django.contrib.auth.models import User
from .models import EmployeeProfile, Skill, EmployeeSkill, EmployeeImage

class EmployeeImageSerializer(serializers.ModelSerializer):
    """Сериализатор для изображения сотрудника."""
    
    class Meta:
        model = EmployeeImage
        fields = ['id', 'image', 'order']

class EmployeeSkillSerializer(serializers.ModelSerializer):
    """Сериализатор для связи сотрудника с навыком."""
    
    skill_name = serializers.CharField(source='skill.name', read_only=True)
    
    class Meta:
        model = EmployeeSkill
        fields = ['id', 'skill_name', 'level', 'description']

class EmployeeProfileSerializer(serializers.ModelSerializer):
    """Сериализатор для профиля сотрудника."""
    
    # source='employee_skills' - указывает на правильную модель
    skills = EmployeeSkillSerializer(source='employee_skills', read_only=True, many=True)
    images = EmployeeImageSerializer(read_only=True, many=True)
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.EmailField(source='user.email', read_only=True)
    
    class Meta:
        model = EmployeeProfile
        fields = [
            'id', 'user', 'username', 'email', 'first_name', 'last_name',
            'patronymic', 'gender', 'skills', 'description', 'hired_at',
            'experience_days', 'images'
        ]
        read_only_fields = ['user', 'username', 'email', 'experience_days']

class EmployeeProfileCreateSerializer(serializers.ModelSerializer):
    """Сериализатор для создания профиля сотрудника (с пользователем)."""
    
    username = serializers.CharField()
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    
    class Meta:
        model = EmployeeProfile
        fields = [
            'first_name', 'last_name', 'patronymic', 'gender',
            'description', 'hired_at', 'username', 'email', 'password'
        ]
    
    def create(self, validated_data):
        """Создание пользователя и профиля сотрудника."""
        username = validated_data.pop('username')
        email = validated_data.pop('email')
        password = validated_data.pop('password')
        
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        
        employee_profile = EmployeeProfile.objects.create(
            user=user,
            first_name=validated_data['first_name'],
            last_name=validated_data['last_name'],
            patronymic=validated_data.get('patronymic'),
            gender=validated_data['gender'],
            description=validated_data.get('description'),
            hired_at=validated_data.get('hired_at')
        )
        
        return employee_profile

class SkillSerializer(serializers.ModelSerializer):
    """Сериализатор для навыка (только название)."""
    
    class Meta:
        model = Skill
        fields = ['id', 'name']

