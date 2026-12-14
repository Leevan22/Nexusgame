from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from aplicacion import views

urlpatterns = [
    path('api/token/', obtain_auth_token),

   
    path('api/plataformas/', views.plataforma_list),
    path('api/plataformas/<int:pk>/', views.plataforma_detail),
    path('api/videojuegos/', views.videojuego_list),
    path('api/videojuegos/<int:pk>/', views.videojuego_detail),
    path('api/solicitudes/', views.solicitud_list),
    path('api/solicitudes/<int:pk>/', views.solicitud_detail),
]