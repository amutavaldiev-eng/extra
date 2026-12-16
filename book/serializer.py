from rest_framework.serializers import ModelSerializer
from .models import *


class RoomSerializer(ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'
        read_only_fields = ['is_deleted', 'deleted_at']



class BookingSerializer(ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'
        read_only_fields = ['user','created_at','is_deleted','deleted_at']