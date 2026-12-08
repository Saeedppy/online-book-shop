import os 
from django.conf import settings


def handle_uploaded_file(f):
    file_path = os.path.join(settings.MEDIA_ROOT, 'files', f.name)
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path,"wb+") as destination:
        for chunk in f.chunks():
            destination.write(chunk)
