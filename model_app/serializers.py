from rest_framework import serializers
from .models import veh_class

class veh_classSerializer(serializers.ModelSerializer):
    class Meta:
        model = veh_class
        fields = ("veh_type", "doors", "drive_train")
