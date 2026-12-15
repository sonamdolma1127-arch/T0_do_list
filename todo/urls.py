from django.urls import path
from.import views
urlpatterns = [
    path('',views.week, name='week'),
    path('create/',views.create_week, name='create_week'),
    path('edit/<int:id>/', views.edit_week,name='edit_week'),
    path('delete/<int:id>',views.delete_week,name='delete_week'),
]