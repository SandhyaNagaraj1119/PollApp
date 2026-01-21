from rest_framework.views import APIView
from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework.permissions import AllowAny
from rest_framework.viewsets import ModelViewSet
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from rest_framework.exceptions import ValidationError




from .models import Poll, Vote
from .serializers import PollSerializer, VoteSerializer

@method_decorator(csrf_exempt, name='dispatch')
class PollViewSet(viewsets.ModelViewSet):
    queryset = Poll.objects.all()
    serializer_class = PollSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        poll_type = serializer.validated_data.get('poll_type')
        options = serializer.validated_data.get('options', [])

        if poll_type == 'checkbox' and not options:
            raise ValidationError("Checkbox polls must have at least one option.")
        if poll_type == 'mentioned' and not serializer.validated_data.get('mentioned_user'):
            raise ValidationError("Mentioned polls must specify a mentioned user.")

        serializer.save(created_by=self.request.user)

    def destroy(self, request, *args, **kwargs):
        poll = self.get_object()
        if poll.created_by != request.user and not request.user.is_superuser:
            return Response({'error': 'You do not have permission to delete this poll'}, status=status.HTTP_403_FORBIDDEN)
        return super().destroy(request, *args, **kwargs)

    def update(self, request, *args, **kwargs):
        poll = self.get_object()
        if poll.created_by != request.user and not request.user.is_superuser:
            return Response({'error': 'You do not have permission to edit this poll.'},status=status.HTTP_403_FORBIDDEN)
        return super().update(request, *args, **kwargs)


    
class VoteViewSet(ModelViewSet):
    queryset = Vote.objects.all()
    serializer_class = VoteSerializer


# class Login(APIView):
    
#     permission_classes = [AllowAny]

#     def post(self, request):
#         username = request.data["username"]
#         password = request.data["password"]
#         print(f"{username} => {password}")

#         if not User.objects.filter(username=username).exists():
#             return Response(data={"message": "User does not exist"}, status=status.HTTP_404_NOT_FOUND)
        
#         user = User.objects.get(username=username)
#         if not user.check_password(password):
#             return Response(data={"message": "Wrong password"}, status=status.HTTP_400_BAD_REQUEST)
        
#         token, created = Token.objects.get_or_create(user=user)
#         print(f"token => {token.key}")
#         print(f"created => {created}")
#         data = {"token": token.key}

#         return Response(data=data, status=status.HTTP_200_OK)

class Login(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        if not username or not password:
            raise ValidationError("Both username and password are required.")

        user = authenticate(username=username, password=password)
        if not user:
            return Response(
                {"message": "Invalid credentials"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        token, created = Token.objects.get_or_create(user=user)
        return Response({"token": token.key}, status=status.HTTP_200_OK)
    


    

