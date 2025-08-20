from rest_framework.views import APIView
from rest_framework import permissions, status
from rest_framework.response import Response
from django.conf import settings
from .serializers import EmiExtraProfileSerializer

class RegisterExtraView(APIView):
    permission_classes = [permissions.AllowAny]
    authentication_classes = []

    def post(self, request):
        secret = request.headers.get("X-Emi-Secret", "")
        if not getattr(settings, "EMI_EXTRA_SECRET", "") or secret != settings.EMI_EXTRA_SECRET:
            return Response({"detail": "Unauthorized"}, status=status.HTTP_401_UNAUTHORIZED)

        ser = EmiExtraProfileSerializer(data=request.data)
        ser.is_valid(raise_exception=True)
        obj = ser.save()
        return Response({"ok": True, "user": obj.user.username}, status=status.HTTP_201_CREATED)
