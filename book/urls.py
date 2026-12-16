from django.urls import path
from .views import *

urlpatterns = [
    path('rooms/', RoomListCreateView.as_view(),name='room_list'),
    path('rooms/<int:pk>/', RoomDetailView.as_view(),name='room_detail'),
    path('booking/',BookingListCreateView.as_view(),name='booking_list_create'),
    path('booking/<int:pk>/',Update_Delete_Booking.as_view(),name='booking_update_delete'),
]
