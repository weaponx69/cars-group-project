from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import veh_class
from .serializers import veh_classSerializer

# Create your views here.
class AllModels(APIView):
    def get(self, request):
        vehicle_models = veh_class.objects.all()
        serializer = veh_classSerializer(vehicle_models, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = veh_classSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
