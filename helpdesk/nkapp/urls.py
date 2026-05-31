from django.urls import path
from django.contrib.auth import views as auth_views
from .import views
from django.contrib import admin 


urlpatterns = [
    path('', views.Basepage, name='home'),
    path('base/', views.Basepage, name='base'),
    path('login/', views.LoginView, name='login'),
    path('logout/', views.LogoutView, name='logout'),
    path('register/', views.RegisterView, name='register'),
    path('password_reset/', auth_views.PasswordResetView.as_view(template_name='password_reset_form.html'), name='password_reset'),
    path('password_reset_done/', auth_views.PasswordResetDoneView.as_view(template_name='password_reset_done.html'), name='password_reset_done'),
    path('password_reset_confirm/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='password_reset_confirm.html'), name='password_reset_confirm'),
    path('password_reset_complete/', auth_views.PasswordResetCompleteView.as_view(template_name='password_reset_complete.html'), name='password_reset_complete'),
    path('tickets/new/', views.TicketCreateView, name='ticket_create'),
    path('tickets/<str:ticket_id>/', views.TicketDetailView, name='ticket_detail'),
    path('api/tickets', views.TicketListCreateAPIView.as_view(), name='api_tickets'),
    path('api/tickets/<str:ticket_id>', views.TicketDetailAPIView.as_view(), name='api_ticket_detail'),
]


# urlpatterns = [
    
#    path('base/', views.Basepage,name="base"),
#    path('login/', views.LoginView,name="login"),
#    path('logout/', views.LogoutView,name="logout"),
#    path('register/', views.RegisterView,name="register"),
#    path('admin/', admin.site.urls),  
#    path('', include('nkapp.urls')),
#    path('accounts/', include('django.contrib.auth.urls')), 
#    path('password_reset/', auth_views.PasswordResetView.as_view(template_name='password_reset_form.html'), name='password_reset'),
#    path('password_reset_done/', auth_views.PasswordResetDoneView.as_view(template_name='password_reset_done.html'), name='password_reset_done'),
#    path('password_reset_confirm/<uidb64>/<token>/',auth_views.PasswordResetConfirmView.as_view(template_name='password_reset_confirm.html'), name='password_reset_confirm'),
#    path('password_reset_complete/', auth_views.PasswordResetCompleteView.as_view(template_name='password_reset_complete.html'), name='password_reset_complete'),

  

  
# ]

