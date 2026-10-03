from django.urls import path
from . import views
urlpatterns=[
    path('',views.home,name='Home'),
    path('listen/',views.listen,name='listen'),
    path('login/', views.login_view,name='login'),
    path('history/',views.history,name='history'),
    path('command/',views.command,name='command'),

]
    