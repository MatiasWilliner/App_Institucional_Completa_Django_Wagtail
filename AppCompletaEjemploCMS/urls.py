from django.contrib import admin
from django.urls import include, path
from django.conf.urls.static import static
from django.conf import settings
from django.contrib.sitemaps.views import sitemap
from django.views.generic import TemplateView

from wagtail import urls as wagtail_urls
from wagtail.admin import urls as wagtailadmin_urls
from wagtail.documents import urls as wagtaildocs_urls

from app_general.sitemaps import StaticViewSitemap, WagtailSitemap

# Obtiene el sitemap de las páginas estáticas del sitio.
sitemaps = {
    'static': StaticViewSitemap,
    'wagtail': WagtailSitemap,
}

urlpatterns = [
    # Urls del sitemap
    path('sitemap.xml', sitemap, {'sitemaps':sitemaps}, name='sitemap'),
    path('robots.txt', TemplateView.as_view(template_name='robots.txt', content_type='text/plain')),
    # Urls de Django
    path('django-admin/', admin.site.urls),
    path('', include('app_novedades.urls')),  
    path('', include('app_general.urls')),
    path('', include('app_trabajo.urls')),  
    path('', include('app_contacto.urls')), 
    # Urls de Wagtail
    path("admin/", include(wagtailadmin_urls)),
    path("documents/", include(wagtaildocs_urls)),
    # Wagtail al final
    path("", include(wagtail_urls)),
]
if settings.DEBUG:
    urlpatterns += static(
        settings.STATIC_URL,
        document_root=settings.STATIC_ROOT
    )

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )
