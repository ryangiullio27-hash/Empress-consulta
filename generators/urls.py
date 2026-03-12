from django.urls import path
from . import views

urlpatterns = [
    path('lucky-day', views.LuckyDayView.as_view(), name='lucky-day'),
]