from django.urls import path
from .views import register, thankyou

urlpatterns = [
    path('', register, name='register'),
    path('thankyou/', thankyou, name='thankyou')
]