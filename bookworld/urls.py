from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import include, path

from store import views as store_views

admin.site.site_header = "Bookworld administration"
admin.site.site_title = "Bookworld"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("store.urls")),
    path("accounts/register/", store_views.register, name="register"),
    path("accounts/", include("django.contrib.auth.urls")),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )
