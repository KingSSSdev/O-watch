import os
from django.http import FileResponse, HttpResponseNotFound
from django.conf import settings


def serve_static_file(request, filepath):
    """Serve static files directly from the static directory"""
    file_path = os.path.join(settings.BASE_DIR, 'static', filepath)
    
    # Security: prevent directory traversal attacks
    if '..' in filepath or not os.path.abspath(file_path).startswith(os.path.abspath(os.path.join(settings.BASE_DIR, 'static'))):
        return HttpResponseNotFound('File not found')
    
    if os.path.exists(file_path) and os.path.isfile(file_path):
        return FileResponse(open(file_path, 'rb'))
    
    return HttpResponseNotFound('File not found')


def serve_media_file(request, filepath):
    """Serve media files directly from the media directory"""
    file_path = os.path.join(settings.BASE_DIR, 'media', filepath)
    
    # Security: prevent directory traversal attacks
    if '..' in filepath or not os.path.abspath(file_path).startswith(os.path.abspath(os.path.join(settings.BASE_DIR, 'media'))):
        return HttpResponseNotFound('File not found')
    
    if os.path.exists(file_path) and os.path.isfile(file_path):
        return FileResponse(open(file_path, 'rb'))
    
    return HttpResponseNotFound('File not found')
