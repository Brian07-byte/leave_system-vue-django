from rest_framework import generics, permissions
from rest_framework_simplejwt.views import TokenObtainPairView
from .models import LeaveRequest
from .serializers import RegisterSerializer, LeaveRequestSerializer

# ---------------------------
# User Registration API
# ---------------------------
class RegisterView(generics.CreateAPIView):
    queryset = LeaveRequest.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

# ---------------------------
# Leave Request List / Create
# ---------------------------
class LeaveListCreateView(generics.ListCreateAPIView):
    serializer_class = LeaveRequestSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Each user can only see their leave requests
        return LeaveRequest.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

# ---------------------------
# Leave Request Detail / Update / Delete
# ---------------------------
class LeaveDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = LeaveRequestSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return LeaveRequest.objects.filter(user=self.request.user)
