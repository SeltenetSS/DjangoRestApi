from rest_framework import serializers
from .models import Student, Course

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'name', 'content', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class StudentSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField(read_only=True)
    course = CourseSerializer(read_only=True)  # nested read-only
    course_id = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(), source='course', write_only=True, allow_null=True, required=False
    )

    class Meta:
        model = Student
        fields = [
            'id','first_name','last_name','email','age',
            'is_active','created_at','updated_at','full_name','course','course_id'
        ]
        read_only_fields = ['created_at','updated_at']

    def get_full_name(self,obj):
        return obj.first_name + " " + obj.last_name

    def validate_age(self,value):
        if value < 5:
            raise serializers.ValidationError("Age must be at least 5")
        return value

    def validate(self,attrs):
        if attrs.get('first_name') and attrs.get('last_name'):
            if attrs.get('first_name').strip().lower() == attrs.get('last_name').strip().lower():
                raise serializers.ValidationError("Student name cannot be the same as its surname")
        return attrs
