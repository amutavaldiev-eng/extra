from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

@api_view(["POST"])
def register(request):
    username = request.data.get("username")
    password = request.data.get("password")
    password2 = request.data.get("password2")
    if not username or not password or not password2:
        return Response({'error':'Complate all'},status=status.HTTP_400_BAD_REQUEST)
    if password != password2:
        return Response({'error':'Both password not match'},status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.filter(username=username).exists()
    if user:
        return Response({'error':'This username is alredy token'},status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.create_user(username=username,password=password)
    return Response({'message':'User created'},status=status.HTTP_201_CREATED)

@api_view(["POST"])
def login_user(request):
    username = request.data.get("username")
    password = request.data.get("password")
    if not username or not password:
        return Response({'error':'Complate all'},status=status.HTTP_400_BAD_REQUEST)
    user  = authenticate(request,username=username,password=password)
    if not user:
        return Response({'error':'Not Faund'},status=status.HTTP_404_NOT_FOUND)
    login(request,user)
    return Response({'message':'Login succses'},status=status.HTTP_200_OK)




@api_view(["GET"])
def logout_user(request):
    logout(request)
    return Response({'message':'Logout succses'},status=status.HTTP_200_OK)





@api_view(["POST"])
@login_required
def change_password(request):
    old_password = request.data.get("old_password")
    new_password = request.data.get("new_password")
    user = request.user
    if not old_password or not new_password :
        return Response({"error":"Complate all"},status=status.HTTP_400_BAD_REQUEST)
    if not user.check_password(old_password):
        return Response({"error":"Old password is incorrect"},status=status.HTTP_400_BAD_REQUEST)
    user.set_password(new_password)
    user.save()
    return Response({"message":"Password changed success"},status=status.HTTP_200_OK)
    
    
    
@api_view(['GET'])
@login_required
def profile(request):
    user = request.user
    return Response({
        'username': user.username,
        'phone': user.profile.phone,
        'bookings_count': user.profile.bookings_count
    })