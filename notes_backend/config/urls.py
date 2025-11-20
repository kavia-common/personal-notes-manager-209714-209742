"""
URL configuration for config project.

Provides:
- /api/health/ for a simple health check
- /api/notes/ and /api/notes/{id}/ for CRUD operations on notes
- /docs and /redoc for interactive API documentation
"""
from django.contrib import admin
from django.urls import path, include, re_path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from django.views.decorators.csrf import csrf_exempt

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
]

openapi_tags = [
    {"name": "Notes", "description": "Operations related to personal notes."},
    {"name": "health", "description": "Health check endpoint."},
]

schema_view = get_schema_view(
   openapi.Info(
      title="Personal Notes API",
      default_version='v1',
      description="REST API for managing personal notes.",
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

def get_full_url(request):
    scheme = request.scheme
    host = request.get_host()
    forwarded_port = request.META.get("HTTP_X_FORWARDED_PORT")

    if ':' not in host and forwarded_port:
        host = f"{host}:{forwarded_port}"

    return f"{scheme}://{host}"

@csrf_exempt
def dynamic_schema_view(request, *args, **kwargs):
    url = get_full_url(request)
    view = get_schema_view(
        openapi.Info(
            title="Personal Notes API",
            default_version='v1',
            description="Interactive Swagger UI for the Personal Notes API.",
        ),
        public=True,
        url=url,
    )
    return view.with_ui('swagger', cache_timeout=0)(request)

urlpatterns += [
    re_path(r'^docs/$', dynamic_schema_view, name='schema-swagger-ui'),
    re_path(r'^redoc/$', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    re_path(r'^swagger\.json$', schema_view.without_ui(cache_timeout=0), name='schema-json'),
]