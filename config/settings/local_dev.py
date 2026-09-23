import socket

from .base import *
from .base import env


DEBUG = env("DJANGO_DEBUG")

SECRET_KEY = env(
    "DJANGO_SECRET_KEY",
    default="vZk63gRGrV9xKtDH3uyIONbNOQiMQrq69vjhdCpaLyDIeT1Bau8kChVL1k9OKwJe",
)

ALLOWED_HOSTS = env.list("DJANGO_ALLOWED_HOSTS", default=["localhost", "0.0.0.0", "127.0.0.1"])

CSRF_TRUSTED_ORIGINS = env.list("DJANGO_CSRF_TRUSTED_ORIGINS")

INSTALLED_APPS = ["whitenoise.runserver_nostatic"] + INSTALLED_APPS

INSTALLED_APPS += ["debug_toolbar"]

MIDDLEWARE += ["debug_toolbar.middleware.DebugToolbarMiddleware"]

DEBUG_TOOLBAR_PANELS = [
    "debug_toolbar.panels.history.HistoryPanel",
    "debug_toolbar.panels.versions.VersionsPanel",
    "debug_toolbar.panels.timer.TimerPanel",
    "debug_toolbar.panels.settings.SettingsPanel",
    "debug_toolbar.panels.headers.HeadersPanel",
    "debug_toolbar.panels.request.RequestPanel",
    "debug_toolbar.panels.sql.SQLPanel",
    "debug_toolbar.panels.staticfiles.StaticFilesPanel",
    "debug_toolbar.panels.templates.TemplatesPanel",
    "debug_toolbar.panels.alerts.AlertsPanel",
    "debug_toolbar.panels.cache.CachePanel",
    "debug_toolbar.panels.signals.SignalsPanel",

    "debug_toolbar.panels.redirects.RedirectsPanel",
]

DEBUG_TOOLBAR_CONFIG = {
    "DISABLE_PANELS": ["debug_toolbar.panels.redirects.RedirectsPanel"],
    "SHOW_TOOLBAR_CALLBACK": lambda request: True,
    "SHOW_TEMPLATE_CONTEXT": True,
}

INTERNAL_IPS = ["localhost", "0.0.0.0", "127.0.0.1"]

hostname, _, ips = socket.gethostbyname_ex(socket.gethostname())
INTERNAL_IPS += [".".join(ip.split(".")[:-1] + ["1"]) for ip in ips]
try:
    _, _, ips = socket.gethostbyname_ex("node")
    INTERNAL_IPS.extend(ips)
except socket.gaierror:

    pass

TEMPLATES[0]["OPTIONS"]["debug"] = True
INSTALLED_APPS += ["django_extensions"]

MEDIA_ROOT = r"D:\Apps\media\nexus\media"

