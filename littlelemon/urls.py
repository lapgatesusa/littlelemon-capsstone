from django.contrib import admin
from django.urls import include, path

from LittleLemonAPI import views as api_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', api_views.index, name='home'),
    path('api/', include('LittleLemonAPI.urls')),
    path('api/', include('djoser.urls')),
    path('api/', include('djoser.urls.authtoken')),
]
