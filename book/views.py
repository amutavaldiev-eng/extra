from django.shortcuts import render
from rest_framework.generics import RetrieveUpdateDestroyAPIView,ListCreateAPIView
from .models import *
from .serializer import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework import generics
from datetime import datetime


class RoomListCreateView(ListCreateAPIView):
    queryset = Room.objects.filter(is_deleted=False)
    serializer_class = RoomSerializer



class RoomDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Room.objects.filter(is_deleted=False)
    serializer_class = RoomSerializer
    
    
    
class BookingListCreateView(APIView):
    def get(self, request):
        bookings = Booking.objects.filter(user=request.user,is_deleted=False)
        serializer = BookingSerializer(bookings, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = BookingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)







class Update_Delete_Booking(APIView):
    def put(self,request,pk):
        booking = Booking.objects.filter(id=pk).first()
        if not booking:
            return Response({"error": "Booking not found"},status=status.HTTP_404_NOT_FOUND)
        serializer = BookingSerializer(booking, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



    def delete(self,request,pk):
        booking = Booking.objects.filter(id=pk).first()
        if not booking:
            return Response({"error": "Booking not found"},status=status.HTTP_404_NOT_FOUND)
        booking.is_deleted = True
        booking.save()
        return Response({"message": "Booking deleted successfully"},status=status.HTTP_200_OK)