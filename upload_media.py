import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
django.setup()

from pathlib import Path
from django.conf import settings
from django.core.files import File
from django.core.files.storage import default_storage

root = Path(settings.MEDIA_ROOT)
for p in root.rglob("*"):
    if p.is_file():
        name = p.relative_to(root).as_posix()
        with open(p, "rb") as f:
            saved = default_storage.save(name, File(f))
        print(name, "->", saved)