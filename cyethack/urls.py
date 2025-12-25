from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework.permissions import AllowAny
from core.views import home
schema_view = get_schema_view(
    openapi.Info(
        title="Cyethack Threat Monitoring API",
        default_version='v1',
        description="Secure Threat Monitoring & Alert Management System",
    ),
    public=True,
    permission_classes=[AllowAny],
)

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),

    
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

  
    path('api/', include('core.urls')),

    
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0)),
]
