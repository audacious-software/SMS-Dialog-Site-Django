"""sms_site URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

import re
import sys

if sys.version_info[0] > 2:
    from django.urls import include, re_path as url # pylint: disable=no-name-in-module
else:
    from django.conf.urls import include, url

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.views.generic import RedirectView
from django.urls import path

admin.autodiscover()
admin.site.enable_nav_sidebar = False

urlpatterns = [
    path('admin/', admin.site.urls),
    url('^accounts/', include('django.contrib.auth.urls')),
    url('^builder/', include('django_dialog_engine_builder.urls')),
    url('^messages/', include('simple_messaging.urls')),
    url('^messages/channels/', include('simple_messaging_switchboard.urls')),
    url('^messages/dialog/support', include('simple_messaging_dialog_support.urls')),
    url('^dashboard/', include('simple_dashboard.urls')),
    url('^research/', include('simple_research.urls')),
    url('^quicksilver/', include('quicksilver.urls')),
    url('^docker/', include('docker_utils.urls')),
    url('^data/', include('simple_data_export.urls')),
    url('^u/', include('url_shortener.urls')),
    url('', include('simple_content.urls')),
    url(r'^$', RedirectView.as_view(pattern_name='simple_dashboard_home', permanent=False)),
]

if sys.version_info >= (3, 10):
    urlpatterns.insert(1, path('markdownfield/', include('markdownfield.urls')))

# if settings.DEBUG:
#     prefix = '__debug__'
#     urlpatterns.append(url(r'^{}/'.format(re.escape(prefix.lstrip('/'))), include('debug_toolbar.urls'),),)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)