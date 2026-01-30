# post_app.views.py
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Car
from .serializers import CarSerializer

# Create your views here.
class AllCars(APIView):
    def get(self, request):
        cars = Car.objects.all()
        serializer = CarSerializer(cars, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CarSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
# class PostDetail(APIView):
#     def get(self, request, post_id):
#         post = Posts.objects.get(id=post_id) 
# # this should be Posts.objects.get(post_id=post_id) 
# # post is the foriegnkey field and the _id is targeting the id field in the Post model
# # I can explain better on Sat and show in the django docs
#         serializer = PostsSerializer(post)
#         return Response(serializer.data)
    
# class PostComments(APIView):
#     def get(self, request, post_id):
#         comments = Comments.objects.filter(post=post_id)
#         serializer = CommentSerializer(comments, many=True)
#         return Response(serializer.data)
    
# class CommentDetail(APIView):
#     def get(self, request, post_id, comment_id):
#         comment = Comments.objects.get(id=comment_id, post=post_id)
#         serializer = CommentSerializer(comment)
#         return Response(serializer.data)