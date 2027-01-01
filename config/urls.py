from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from config.views import home

urlpatterns = [
    path("admin/", admin.site.urls),

    # Встроенные маршруты аутентификации Django: login, logout, password_change
    # Дают имена URL: "login", "logout", "password_change". Шаблон login: registration/login.html
    path("accounts/", include("django.contrib.auth.urls")),

    path("", home, name="home"),
    #path("accounts/", include("apps.users.urls")),      # namespace users
    #path("rooms/", include("apps.rooms.urls")),          # namespace rooms
    #path("bar/", include("apps.bar.urls")),              # namespace bar
    #path("menu/", include("apps.menu.urls")),            # namespace menu
   # path("events/", include("apps.events.urls")),        # namespace events
    #path("portal/", include("apps.portal.urls")),        # namespace portal

    # REST API версии 1
    #path("api/v1/", include("config.api_urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)