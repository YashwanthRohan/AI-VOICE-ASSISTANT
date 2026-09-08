from django.urls import path
from . import views
urlpatterns=[
    path('',views.home,name='Home'),
    path('listen/',views.listen,name='listen'),
    #path('whatsapp/', views.whatsapp, name='whatsapp'),

]
