from django.contrib import admin
from django.urls import path
from .views import dashboard,db_post_notify,db_pre_notify

urlpatterns = [
    path('admin/', admin.site.urls),
    path('viewdashboard/',dashboard,name='dashboard'),
    path('dbpostnotify/<int:customer_id>',db_post_notify,name='db_post_notify'),
    path('dbprenotify/<int:customer_id>',db_pre_notify,name='db_pre_notify')
]