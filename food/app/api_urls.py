from django.urls import path

from .api_views import TableListCreateAPIView,MenuListCreateAPIView,LoginView,register_view
from .api_views import MenuDetailAPIView,OrderAPIView,MenuListAPIView,OrderCreateAPIView,GenerateBillAPIView





urlpatterns = [
    # Table add/get
    path('tables/', TableListCreateAPIView.as_view(), name='table-list-create'),  # http://127.0.0.1:1111/api/tables/
    
    path('menu/', MenuListCreateAPIView.as_view()),
    path('menu/<int:pk>/', MenuDetailAPIView.as_view()),
    path('menuGF/', MenuListAPIView.as_view()), #get+fillter
    
    
    path('orders/', OrderAPIView.as_view(), name='orders'),
    path('order/', OrderCreateAPIView.as_view(), name='orders'),
    
    path('bill/<int:table_id>/', GenerateBillAPIView.as_view()),
    
    path('login/', LoginView.as_view(), name='login'),
    path('register/', register_view, name='register'),
    
   
    
   
    
   
    
    


    
    
    
     
    
    
]
