from django.contrib import admin
from django.urls import path, include

from configapp.views import *
from app1.views import *
from app2.views import *
urlpatterns = [
    path('admin/', admin.site.urls),
    path('configapp/', include('configapp.urls')),
    path('app1/', include('app1.urls')),
    path('app2/', include('app2.urls'))
]
