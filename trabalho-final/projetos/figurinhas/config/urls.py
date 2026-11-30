from django.conf import settings
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.static import serve

urlpatterns = [
    path("admin/", admin.site.urls),
    path("contas/", include("contas.urls")),
    path("", include("album.urls")),
    # Imagens enviadas pelos usuários. Num servidor grande isso ficaria com o Nginx;
    # aqui o próprio Django entrega, para o ambiente ter só dois containers.
    re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT}),
]

admin.site.site_header = "Álbum de Figurinhas — administração"
admin.site.site_title = "Álbum de Figurinhas"
