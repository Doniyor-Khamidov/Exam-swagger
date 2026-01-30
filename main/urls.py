from django.urls import path
from .views import *

urlpatterns = [
    path('suv/', SuvListCreate.as_view()),
    path('suv/<int:pk>/', SuvDetail.as_view()),

    path('mijoz/', MijozListCreate.as_view()),

    path('buyurtma/', BuyurtmaListCreate.as_view()),

    path('admin/', AdminList.as_view()),
    path('admin/<int:pk>/', AdminDetail.as_view()),
]
