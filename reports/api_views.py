from rest_framework import generics, permissions, response, views
from .models import Complaint
from .serializers import ComplaintSerializer, ComplaintStatusSerializer


class ComplaintListCreateAPIView(generics.ListCreateAPIView):
    queryset = Complaint.objects.all().order_by("-created_at")
    serializer_class = ComplaintSerializer
    permission_classes = [permissions.AllowAny]


class ComplaintDetailAPIView(generics.RetrieveAPIView):
    queryset = Complaint.objects.all()
    serializer_class = ComplaintSerializer
    permission_classes = [permissions.AllowAny]


class ComplaintDeleteAPIView(generics.DestroyAPIView):
    queryset = Complaint.objects.all()
    serializer_class = ComplaintSerializer
    permission_classes = [permissions.IsAdminUser]


class ComplaintStatusUpdateAPIView(generics.UpdateAPIView):
    queryset = Complaint.objects.all()
    serializer_class = ComplaintStatusSerializer
    permission_classes = [permissions.IsAdminUser]
    http_method_names = ["patch"]


class CategoryListAPIView(views.APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request, *args, **kwargs):
        data = [
            {"value": value, "label": label}
            for value, label in Complaint.CATEGORY_CHOICES
        ]
        return response.Response(data)