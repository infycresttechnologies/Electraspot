from django.contrib import admin
from django.urls import path, include
from myapp import views

urlpatterns = [
  path("index",views.index,name='index'),
  path("user/user_login",views.user_login,name='user_login'),
  path("user/contact",views.contact,name='contact'),
  path("user/u_sign_up",views.u_sign_up,name='u_sign_up'),
  path("user/u_dash",views.u_dash,name='u_dash'),
  path("user/search_station",views.search_station,name='search_station'),
  path("user/near_station",views.near_station,name='near_station'),
  path("user/view_price",views.view_price,name='view_price'),
  path("user/select_slot",views.select_slot,name='select_slot'),
  path("user/d_amount",views.d_amount,name='d_amount'),
  path("user/e_wallet",views.e_wallet,name='e_wallet'),
  path("user/confirm",views.confirm,name='confirm'),
  path("user/feedback",views.feedback,name='feedback'),
  path("",views.home,name='home'),
  path("admin/a_dash",views.a_dash,name='a_dash'),
  path("admin/generate_report",views.generate_report,name='generate_report'),
  path("admin/home_page",views.home_page,name='home_page'),
  path("admin/a_login",views.a_login,name='a_login'),
  path("admin/manage_feedback",views.manage_feedback,name='manage_feedback'),
  path("admin/manage_odetails",views.manage_odetails,name='manage_odetails'),
  path("admin/manage_stations",views.manage_stations,name='manage_stations'),
  path("admin/manage_users",views.manage_users,name='manage_users'),
  path("admin/payment_billing",views.payment_billing,name='payment_billing'),
  path("owner/booking_manage",views.booking_manage,name='booking_manage'),
  path("owner/feedback_manage",views.feedback_manage,name='feedback_manage'),
  path("owner/ohome_page",views.ohome_page,name='ohome_page'),
  path("owner/o_dashboard",views.o_dashboard,name='o_dashboard'),
  path("owner/login",views.login,name='login'),
  path("owner/payment_manage",views.payment_manage,name='payment_manage'),
  path("owner/profile",views.profile,name='profile'),
  path("owner/report",views.report,name='report'),
  path("owner/slot_charger",views.slot_charger,name='slot_charger'),
  path("owner/manage_station",views.manage_station,name='manage_station'),
  path("owner/forget_password",views.forget_password,name='forget_password'),
  path("owner/reset_password",views.reset_password,name='reset_password')








    
]