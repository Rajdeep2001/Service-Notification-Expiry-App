from django.contrib import admin
from django.urls import path
from .views import getUsers,delete_user


urlpatterns = [
    path('admin/', admin.site.urls),
    path('viewusers/',getUsers,name='users'),
    path('deleteuser/<int:user_id>',delete_user, name='user_delete'),

    # path('viewusers/', include('createUser.urls', 'users'))
]