"""
Main URL configuration for EventHub project.
"""

from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from django.views.static import serve
from user.admin import eventhub_admin 

# ✅ If you have EventHub/views.py with a home function:
from . import views   # remove this line if home is inside "user/views.py"

urlpatterns = [
    # Django admin
    path("admin/", eventhub_admin.urls),

    # Home page route
    path('', views.home, name='home'),  # 👈 If home is in user/views.py, replace with: from user import views

    # Routes from "user" app
    path('user/', include('user.urls')),
]

# ✅ Media serving in development & single-container deployments (images, banners, etc.)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
else:
    urlpatterns += [
        re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
    ]
