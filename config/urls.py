"""Rutas principales del proyecto MS Electrical."""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.http import HttpResponsePermanentRedirect
from django.templatetags.static import static as static_url
from django.urls import include, path

from apps.core.sitemaps import SITEMAPS


def favicon(request):
    """Google y los navegadores piden /favicon.ico en la raíz."""

    return HttpResponsePermanentRedirect(
        static_url("images/brand/favicon.ico")
    )


urlpatterns = [
    path(
        "favicon.ico",
        favicon,
        name="favicon",
    ),
    path(
        "admin/",
        admin.site.urls,
    ),
    path(
        "sitemap.xml",
        sitemap,
        {
            "sitemaps": SITEMAPS,
        },
        name="sitemap",
    ),
    path(
        "servicios/",
        include("apps.services.urls"),
    ),
    path(
        "proyectos/",
        include("apps.portfolio.urls"),
    ),
    path(
        "cotizacion/",
        include("apps.quotes.urls"),
    ),
    path(
        "",
        include("apps.core.urls"),
    ),
]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )