from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Complaint, Category
from .serializers import ComplaintSerializer, CategorySerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]


class ComplaintViewSet(viewsets.ModelViewSet):
    serializer_class = ComplaintSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        if user.is_superuser or user.profile.role == "ADMIN":
            return Complaint.objects.all().order_by("-created_at")

        if user.profile.role == "STAFF":
            return Complaint.objects.filter(assigned_staff=user).order_by("-created_at")

        return Complaint.objects.filter(user=user).order_by("-created_at")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
