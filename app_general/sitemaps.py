from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from app_novedades.models import EventosIndexPage, NoticiasIndexPage
from app_trabajo.models import AreasIndexPage, TalleresIndexPage

from wagtail.models import Page

# Basicamente, Django llama a items() y obtiene el listado de páginas. Por cada una usa location() y 
# genera la URL. Finalmente arma el XML

# Crea una clase que hereda de Sitemap. Esta clase define qué URLs van a aparecer en el sitemap
class StaticViewSitemap(Sitemap):
    # Indica la importancia de esas páginas (valor entre 0.0 y 1.0)
    priority = 0.9
    # Indica cada cuánto cambia el contenido
    changefreq = "weekly"

    # Lista con las páginas estáticas del sitio para incluir en el sitemap. Usa el nombre definido en urls.py de la app
    def items(self):
        return ['app_general:home', 'app_general:sobre_nosotros', 'app_contacto:contacto',]

    #Convierte cada item en una URL real
    def location(self, item):
        return reverse(item)
    
    # Django llama a items() y obtiene el listado de páginas. Por cada una usa location() y 
    # genera la URL. Finalmente arma el XML


class WagtailSitemap(Sitemap):
    # Indica la importancia de esas páginas (valor entre 0.0 y 1.0)
    priority = 0.9
    # Indica cada cuánto cambia el contenido
    changefreq = "weekly"

    # Lista con las páginas de Wagtail del sitio para incluir en el sitemap. 
    # Se obtiene todas las páginas a traves de los objetos definidos para Wagtail
    def items(self):
        # Devuelve todas las páginas de Wagtail que son del tipo AreasIndexPage, TalleresIndexPage, NoticiasIndexPage y EventosIndexPage
        return Page.objects.live().public().type(
            AreasIndexPage,
            TalleresIndexPage,
            NoticiasIndexPage,
            EventosIndexPage,
        ).specific()

    # Convierte cada item en una URL real
    def location(self, item):
        return item.get_url()