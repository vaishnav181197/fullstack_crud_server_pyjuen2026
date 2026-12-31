from django.shortcuts import render
from api.models import *
from api.serializers import *
from rest_framework.viewsets import ModelViewSet
# Create your views here.


class ProductModelViewSet(ModelViewSet):
    serializer_class=ProductSerializer
    queryset=Product.objects.all()
