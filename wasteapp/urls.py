'''from django.urls import path
from . import views


urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('update/<int:pk>/', views.update_fill, name='update_fill'),
    path('upload/', views.upload_report, name='upload_report'),
    #path('export/', views.export_csv, name='export_csv'),
    path('export_csv/', views.export_csv, name='export_csv'),
]'''

'''from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('update/<int:pk>/', views.update_fill, name='update_fill'),
    path('upload_report/', views.upload_report, name='upload_report'),
    path('export_csv/', views.export_csv, name='export_csv'),
]'''

from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('add/', views.upload_report, name='upload_report'),
    path('export_csv/', views.export_csv, name='export_csv'),
    path('generate_report/', views.generate_report, name='generate_report'),
]
