from django.views.generic import TemplateView

class DashboardView(TemplateView):
    template_name = "dashboard.html"
    
class MenuManagementView(TemplateView):
    template_name = "menu.html"    
     

class CreateOrderView(TemplateView):
    template_name = "order.html"

class BillingView(TemplateView):
    template_name = "bill.html"
    
class login(TemplateView) :
    template_name = "login.html"
    
class register(TemplateView):
    template_name = "register.html"
        
      



