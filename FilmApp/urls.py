from django.urls import path
from .views import asosiy_sahifa, kino_list, kino_detail

urlpatterns = [
    path('', asosiy_sahifa, name='asosiy'),
    path('kinolar/', kino_list, name='kino_list'),
    path('kinolar/<int:pk>/', kino_detail, name='kino_detail'),
]
