import os
from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

# 1. Initialize Django BEFORE importing FastAPI routers or Django models
django_app = get_asgi_application()

from api.main import fastapi_app

# 2. Mount Django under FastAPI so /admin works alongside your API
fastapi_app.mount("/", django_app)

application = fastapi_app