import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "gestion_scolaire.settings")
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

if not User.objects.filter(username="admin").exists():
    user = User.objects.create_superuser(
        username="admin",
        email="admin@example.com",
        password="admin12345"
    )
    user.role = "admin"
    user.save()
    print("Superuser créé : admin / admin12345")
else:
    print("Superuser déjà existant")
