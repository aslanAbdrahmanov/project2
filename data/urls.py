from django.urls import path, include
from.views import UserList, Create_data, Update_data

urlpatterns = [
    path('list/', UserList.as_view()),
    path('create_data', Create_data.as_view()),
    path('update_data/<int:pk>/', Update_data.as_view())
]