


# from django.shortcuts import render
from .models import User
# from django.shortcuts import get_object_or_404
from .serializers import UserSerializer
from rest_framework import viewsets
# from rest_framework.response import Response
# from rest_framework import status

# # Create your views here.
# class UserViewSet(viewsets.ViewSet):

#     def list(self, request):
#         snippets = User.objects.all()
#         serializer = UserSerializer(snippets, many=True)
#         return Response(serializer.data)

#     def create(self, request):
#         serializer = UserSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     def retrieve(self, request, pk):
#         xyz = User.objects.filter(id=pk)
#         if xyz:
#             snippet = User.objects.get(id=pk)
#             serializer = UserSerializer(snippet)
#             return Response(serializer.data)
#         else:
#             return Response({"error": "Student not found"},status=status.HTTP_404_NOT_FOUND)

#     def update(self, request, pk):
#         snippet = User.objects.get(id=pk)
#         serializer = UserSerializer(snippet, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     def partial_update(self, request, pk):
#         snippet = User.objects.get(id=pk)
#         serializer = UserSerializer(snippet, data=request.data, partial=True)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     def destroy(self, request, pk):
#         snippet = User.objects.get(id=pk)
#         snippet.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)





class UserViewSet(viewsets.ModelViewSet):

    queryset = User.objects.all()
    serializer_class = UserSerializer
   