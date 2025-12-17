from django.urls import path
from projectapp import views
urlpatterns = [
    path('', views.home,name='home'),
    path('about/', views.about,name='about'),
    path('contact/', views.contact,name='contact'),
    path( 'donation/', views.donation,name='donation'),
    path( 'event/', views.event,name='event'),
    path( 'feature/', views.feature,name='feature'),
    path( 'Index/', views.Index,name='Index'),
    path( 'service/', views.service,name='service'),
    path( 'team/',views.team,name='team'),
    path( 'testimonial/',views.testimonial,name='testimonial'),

]