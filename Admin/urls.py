from django.urls import path
from .views import *

urlpatterns = [
   path("dashboard/",  dashboard, name="dashboard"),
   path('mahsulotlar/', mahsulotlar, name='mahsulotlar'),
   path('buyurtmalar/', buyurtmalar, name='buyurtmalar'),
   path('mijozlar/', mijozlar, name='mijozlar'),
   path('hisobotlar/', hisobotlar, name='hisobotlar'),
   path('adminnav/', adminnav, name='adminnav'),
   path('adminbars/', adminbars, name='adminbars'),
   path('api/sotuvlar/', sotuvlar_api, name='sotuvlar_api'),
   path('api/kategoriyalar/', kategoriya_api, name='kategoriya_api'),
   path('mahsulot_json/<int:id>/', mahsulot_json, name='mahsulot_json'),
   path('mahsulotlar/ochirish/<int:id>/', mahsulot_ochirish, name='mahsulot_ochirish'),
]