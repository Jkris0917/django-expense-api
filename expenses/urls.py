from django.urls import path
from . import views,auth_views

urlpatterns = [
    #auth endpoints
    path('auth/login/', auth_views.login, name='login'),
    path('auth/logout/', auth_views.logout, name='logout'),
    
    #app endpoints
    path('expenses/', views.expense_list, name='expense-list'),
    path('expenses/<int:pk>/', views.expense_detail, name='expense-detail'),
    path('summary/', views.summary, name='summary'),
    
]
