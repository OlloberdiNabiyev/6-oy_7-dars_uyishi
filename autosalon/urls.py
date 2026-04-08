from django.urls import path
from .views import home,car_detail,filter_car

urlpatterns = [
    path('',home,name='home'),
    path('car/<int:id>/',car_detail,name='detail'),
    path('filter_car/<int:brand_id>/',filter_car,name='filter')
]