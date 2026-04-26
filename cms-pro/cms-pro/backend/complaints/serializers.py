from rest_framework import serializers
from .models import Complaint, Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"


class ComplaintSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source="user.username")
    assigned_staff_name = serializers.SerializerMethodField()

    class Meta:
        model = Complaint
        fields = "__all__"

    def get_assigned_staff_name(self, obj):
        return obj.assigned_staff.username if obj.assigned_staff else None
