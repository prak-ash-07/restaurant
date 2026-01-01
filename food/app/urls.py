from django.urls import path
from .views import (
    DashboardView,
    MenuManagementView,
    CreateOrderView,
    BillingView,
    login,
    register
  
)

urlpatterns = [
    
    path('',login.as_view()),
    path('register/',register.as_view()),
    path('dash/', DashboardView.as_view(), name='dashboard'),             # 1️⃣ Dashboard
    path('menu/', MenuManagementView.as_view(), name='menu'), 
    path('orders/', CreateOrderView.as_view(), name='create-order'),  # 2️⃣ Waiter
    path('billing/', BillingView.as_view(), name='billing'),         # 3️⃣ Cashier
    
    # path('menu/', MenuManagementView.as_view(), name='menu'),        # 4️⃣ Manager
    # path('tables/', TableManagementView.as_view(), name='tables'),   # 5️⃣ Manager
]



