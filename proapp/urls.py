from django.urls import path
from .import views as v     #importing views

#all the urls should be inside the box
urlpatterns = [
    path('',v.home, name='home'),        #Adding views
    path('base/',v.base, name='base'),
    path('contact/',v.contact, name='contact'),
    path('cont/',v.cont, name ='cont'),
    path('products/',v.products, name ='products'),
    path('register/',v.register, name ='register'),
    path('login/',v.signin, name ='signin'),
    path('logout/',v.signout, name ='signout'),      #'signout' will be in <a href> of home.html
    path('list/',v.list, name ='list'),
    path('item/<int:pk>/delete',v.dlt, name ='dlt'),   #passing primary key through url
    path('item/<int:pk>/edit',v.edit, name ='editt'),
]