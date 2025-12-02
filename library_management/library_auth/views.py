from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import UserRegistrationSerializer
from django.shortcuts import render

# Create your views here.
def login_view(request):
    # TODO: implement login logic
    return render(request, 'auth/login.html')

def logout_view(request):
    # TODO: implement logout logic
    pass

def register_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        age = request.POST.get('age')
        address = request.POST.get('address')
        mobilenumber = request.POST.get('mobilenumber')
        # TODO: implement registration logic (create user, validation)
        pass
    return render(request, 'auth/register.html')

@api_view(['POST'])
def register_api(request):
    """
    API endpoint for user registration.
    Accepts: POST with JSON body containing name, email, password, password_repeat, age, address, mobilenumber
    """
    if request.method == 'POST':
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "message": "User registered successfully!",
                    "user": serializer.data
                },
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
