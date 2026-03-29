from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.http import FileResponse, HttpResponseNotFound
import os


def serve_file(request, filepath, file_type='static'):
    """Serve static or media files"""
    base_dir = 'static' if file_type == 'static' else 'media'
    file_path = os.path.join(settings.BASE_DIR, base_dir, filepath)
    
    # Security check
    if '..' in filepath:
        return HttpResponseNotFound('Not found')
    
    if os.path.exists(file_path) and os.path.isfile(file_path):
        try:
            return FileResponse(open(file_path, 'rb'))
        except:
            return HttpResponseNotFound('Not found')
    
    return HttpResponseNotFound('Not found')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('annonces.urls')),
    path('montres/', include('montres.urls')),
    path('panier/', include('panier.urls')),
]

# Static and media files in development
if settings.DEBUG:
    urlpatterns += [
        re_path(r'^static/(.*)$', lambda r, fp: serve_file(r, fp, 'static')),
        re_path(r'^media/(.*)$', lambda r, fp: serve_file(r, fp, 'media')),
    ]
