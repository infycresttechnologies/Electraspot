from django.shortcuts import render
def index(request):
    return render(request,'index.html')
# Create your views here.


def login_page(request):
    return render(request,'user/login_page.html')


def user_login(request):
    return render(request,'user/user_login.html')

def contact(request):
    return render(request,'user/contact.html')

def u_sign_up(request):
    return render(request,'user/u_sign_up.html')

def u_dash(request):
    return render(request,'user/u_dash.html')

def search_station(request):
    return render(request,'user/search_station.html')

def near_station(request):
    return render(request,'user/near_station.html')

def view_price(request):
    return render(request,'user/view_price.html')

def select_slot(request):
    return render(request,'user/select_slot.html')

def d_amount(request):
    return render(request,'user/d_amount.html')

def e_wallet(request):
    return render(request,'user/e_wallet.html')

def confirm(request):
    return render(request,'user/confirm.html')

def feedback(request):
    return render(request,'user/feedback.html')

def home(request):
    return render(request,'user/home.html')

def a_dash(request):
    return render(request,'admin/a_dash.html')

def a_login(request):
    return render(request,'admin/a_login.html')

def generate_report(request):
    return render(request,'admin/generate_report.html')

def home_page(request):
    return render(request,'admin/home_page.html')

def manage_feedback(request):
    return render(request,'admin/manage_feedback.html')

def manage_odetails(request):
    return render(request,'admin/manage_odetails.html')

def manage_stations(request):
    return render(request,'admin/manage_stations.html')

def manage_users(request):
    return render(request,'admin/manage_users.html')

def payment_billing(request):
    return render(request,'admin/payment_billing.html')

def booking_manage(request):
    return render(request,'owner/booking_manage.html')

def feedback_manage(request):
    return render(request,'owner/feedback_manage.html')

def ohome_page(request):
    return render(request,'owner/ohome_page.html')

def o_dashboard(request):
    return render(request,'owner/o_dashboard.html')

def login(request):
    return render(request,'owner/login.html')

def payment_manage(request):
    return render(request,'owner/payment_manage.html')

def profile(request):
    return render(request,'owner/profile.html')

def report(request):
    return render(request,'owner/report.html')

def slot_charger(request):
    return render(request,'owner/slot_charger.html')

def manage_station(request):
    return render(request,'owner/manage_station.html')

def forget_password(request):
    return render(request,'owner/forget_password.html')

def reset_password(request):
    return render(request,'owner/reset_password.html')

