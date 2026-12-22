from django.shortcuts import render
from .models import Food,Category
from .serializers import CategorySerializer,FoodSerializer
from rest_framework .response import Response
from rest_framework .decorators import api_view

@api_view(['GET'])
def all_category(request):
    category_obj=Category.objects.all()
    categoryserializer_obj=CategorySerializer(category_obj,many=True)
    category_json_data=categoryserializer_obj.data
    return Response(category_json_data)

