from django.urls import path
from . import views

urlpatterns = [
    path("book/", views.book_view, name="book"),
    path("reservations/", views.reservations_view, name="reservations"),
]
