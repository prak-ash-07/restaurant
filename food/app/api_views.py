from rest_framework.views import APIView,View
from rest_framework.response import Response
from rest_framework import status
from .models import Table,Menu,Order
from .serializers import TableSerializer,MenuSerializer,OrderSerializer
from django.shortcuts import get_object_or_404
from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login

class TableListCreateAPIView(APIView):

    def get(self, request):
        tables = Table.objects.all()
        serializer = TableSerializer(tables, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = TableSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# -------------------------
# Menu APIs
# -------------------------
class MenuListCreateAPIView(APIView):

    def get(self, request):
        # Show only available menus
        menus = Menu.objects.all()
        serializer = MenuSerializer(menus, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MenuSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
class MenuListAPIView(APIView):
    def get(self, request):
        menus = Menu.objects.filter(available=True)
        serializer = MenuSerializer(menus, many=True)
        return Response(serializer.data)        
        
class MenuDetailAPIView(APIView):

    def patch(self, request, pk):
        menu = get_object_or_404(Menu, pk=pk)
        serializer = MenuSerializer(
            menu,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        menu = get_object_or_404(Menu, pk=pk)
        menu.delete()
        return Response(
            {"message": "Menu deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )


# -------------------------
# Order APIs
# -------------------------      
        
        
class OrderAPIView(APIView):

    def get(self, request):
        orders = Order.objects.all()
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = OrderSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Order placed successfully"},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)     
    

class OrderCreateAPIView(APIView):
    def post(self, request):
        serializer = OrderSerializer(data=request.data)
        if serializer.is_valid():
            order = serializer.save()
            return Response(
                {"message": "Order placed successfully", "order_id": order.id},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)      
    
    

from rest_framework.views import APIView
from rest_framework.response import Response
from decimal import Decimal

class GenerateBillAPIView(APIView):
    def get(self, request, table_id):
        orders = Order.objects.filter(
            table_id=table_id,
            status__in=['placed', 'kitchen']
        )

        if not orders.exists():
            return Response({"error": "No active orders"}, status=400)

        bill_items = []
        total = Decimal('0.00')

        for order in orders:
            for item in order.items.all():
                subtotal = item.menu.price * item.quantity
                total += subtotal

                bill_items.append({
                    "menu_name": item.menu.name,
                    "price": item.menu.price,
                    "quantity": item.quantity,
                    "subtotal": subtotal
                })

        tax = total * Decimal('0.05')   # 5% tax
        grand_total = total + tax

        return Response({
            "table_id": table_id,
            "table_number": orders.first().table.table_number,
            "items": bill_items,
            "total": total,
            "tax": tax,
            "grand_total": grand_total
        })


# loginnnnnnnnnnnnnnnnn

from django.db import connection
def register_view(request):
    error = None

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role')

        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO register (username, password, role)
                    VALUES (%s, %s, %s)
                    """,
                    [username, password, role]
                )

            return redirect('login')

        except Exception as e:
            error = "Username already exists"

    return render(request, 'register.html', {'error': error})


class LoginView(View):

    def get(self, request):
        # Show login page
        return render(request, 'login.html')

    def post(self, request):
        error = None

        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role')

        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, role
                FROM register
                WHERE username = %s
                  AND password = %s
                  AND role = %s
                """,
                [username, password, role]
            )
            user = cursor.fetchone()

        if user:
            request.session['user_id'] = user[0]
            request.session['role'] = user[1]

            if role == 'manager':
                return redirect('/dash/')
            elif role == 'waiter':
                return redirect('/orders/')
            elif role == 'cashier':
                return redirect('/billing/')
        else:
            error = "Invalid credentials"

        return render(request, 'login.html', {'error': error})