from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response

# GET API
@api_view(['GET'])
def get_api(request):
    return Response({"message": "Hello! This is a GET API response."})

@api_view(['GET'])
def introduction(request):
    return Response(
        {
            "Name":"sonali jaiswal", 
            "Address":"i am from uttar pradesh",
            "about":"I am a student"
            })

@api_view(['GET'])
def get_apis(request):
    return Response({"message":"I LOVE YOU MOTU"})

# POST API
@api_view(['POST'])
def post_api(request):
    data = request.data  # user jo data bhejega wo yahan milega
    return Response({
        "message": "Data received successfully!",
        "your_data": data
    })
