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

@api_view(['POST'])
def add_category(request):
    print(request.data)
    categoryserializer_obj=CategorySerializer(data=request.data)
    print(categoryserializer_obj.is_valid())
    if categoryserializer_obj.is_valid():
        categoryserializer_obj.save()
        return Response("category saved")
    return Response(categoryserializer_obj.errors)


@api_view(['PUT'])
def update_category(request,id):
    print(request.data)
    category_obj=Category.objects.get(id=id)
    categoryserializer_obj=CategorySerializer(data=request.data,instance=category_obj,partial=True)
    print(categoryserializer_obj.is_valid())
    if categoryserializer_obj.is_valid():
        categoryserializer_obj.save()
        return Response("category updated")
    return Response(categoryserializer_obj.errors)


@api_view(['GET'])
def all_foods(request):
    food_obj=Food.objects.all()
    foodserializer_obj=FoodSerializer(food_obj,many=True)
    food_json_data=foodserializer_obj.data
    return Response(food_json_data)

@api_view(['GET'])
def food_detail(request,id):
    food_obj=Food.objects.get(id=id)
    foodserializer_obj=FoodSerializer(food_obj,many=False)
    food_json_data=foodserializer_obj.data
    return Response(food_json_data)

@api_view(['POST'])
def add_food(request):
    print(request.data)
    foodserializer_obj=FoodSerializer(data=request.data)
    print(foodserializer_obj.is_valid())
    if foodserializer_obj.is_valid():
        foodserializer_obj.save()
        return Response("food is saved")
    return Response(foodserializer_obj.errors)

@api_view(['PUT'])
def update_food(request,id):
    print(request.data)
    food_obj=Food.objects.get(id=id)
    foodserializer_obj=FoodSerializer(data=request.data,instance=food_obj,partial=True)
    print(foodserializer_obj.is_valid())
    if foodserializer_obj.is_valid():
        foodserializer_obj.save()
        return Response("food is updated")
    return Response(foodserializer_obj.errors)
