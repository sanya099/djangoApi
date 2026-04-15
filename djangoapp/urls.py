from django.contrib import admin
from django.urls import path, include, re_path
from rest_framework.permissions import AllowAny
from rest_framework.schemas import get_schema_view

# Swagger imports
from drf_yasg.views import get_schema_view as swagger_schema_view
from drf_yasg import openapi

# ✅ JWT imports
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


# 🔹 Basic DRF Schema
schema_view = get_schema_view(
    title="Library API",
    description="Book Borrow Return System",
    version="1.0"
)

# 🔹 Swagger Schema
swagger_view = swagger_schema_view(
    openapi.Info(
        title="Library API",
        default_version='v1',
        description="Library Management APIs",
    ),
    public=True,
    permission_classes=[AllowAny],
)


urlpatterns = [
    # 🔹 Admin Panel
    path('admin/', admin.site.urls),

    # 🔹 API Routes
    path('api/', include('app.urls')),

    # 🔐 JWT Authentication APIs (VERY IMPORTANT 🔥)
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # 🔹 Basic Schema
    path('schema/', schema_view),

    # 🔹 Swagger UI
    re_path(r'^swagger/$', swagger_view.with_ui('swagger', cache_timeout=0)),
]