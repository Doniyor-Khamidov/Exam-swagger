from rest_framework.views import APIView
from rest_framework.generics import ListCreateAPIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework import status
from .serializers import *
from .models import *

class SuvListCreate(APIView):
    def get(self, request):
        suv = Suv.objects.all()
        return Response(SuvSerializer(suv, many=True).data)

    def post(self, request):
        serializer = SuvSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

class SuvDetail(APIView):
    def get(self, request, pk):
        suv = get_object_or_404(Suv, pk=pk)
        return Response(SuvSerializer(suv).data)

    def put(self, request, pk):
        suv = get_object_or_404(Suv, pk=pk)
        serializer = SuvSerializer(suv, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def patch(self, request, pk):
        suv = get_object_or_404(Suv, pk=pk)
        serializer = SuvSerializer(suv, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        suv = get_object_or_404(Suv, pk=pk)
        suv.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class MijozListCreate(APIView):
    def get(self, request):
        qs = Mijoz.objects.all()
        search = request.GET.get('search')
        if search:
            qs = qs.filter(
                models.Q(ism__icontains=search) |
                models.Q(tel__icontains=search)
            )
        return Response(MijozSerializer(qs, many=True).data)

    def post(self, request):
        serializer = MijozSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

class BuyurtmaListCreate(ListCreateAPIView):
    queryset = Buyurtma.objects.all()
    serializer_class = BuyurtmaSerializer
    filterset_fields = ['suv', 'mijoz']
    ordering_fields = ['sana']

class AdminList(APIView):
    def get(self, request):
        admin = Admin.objects.all()
        return Response(AdminSerializer(admin, many=True).data)

class AdminDetail(APIView):
    def get(self, request, pk):
        admin = get_object_or_404(Admin, pk=pk)
        return Response(AdminSerializer(admin).data)
