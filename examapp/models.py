from django.db import models

class Category(models.Model):
    category_name=models.CharField(max_length=50)


class Food(models.Model):
    food_name=models.CharField(max_length=20)
    food_price=models.IntegerField()
    food_quantity=models.IntegerField()
    category_name=models.ForeignKey(Category,on_delete=models.CASCADE)
    
