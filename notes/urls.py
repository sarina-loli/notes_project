from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/',views.register,name='register'),
    path('notes/',views.note_list,name='note_list'),
    path('create/',views.create_note,name='create_note'),
    path('edit/<int:pk>/',views.edit_note,name='edit_note'),
    path('delete/<int:pk>/',views.delete_note,name='delete_note'),
]