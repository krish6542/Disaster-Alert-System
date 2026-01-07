import os
import django
from django.contrib.auth import get_user_model

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'disaster_project.settings')
django.setup()

User = get_user_model()
username = 'admin'
email = 'admin@example.com'
password = 'admin'

try:
    if User.objects.filter(username=username).exists():
        user = User.objects.get(username=username)
        user.set_password(password)
        user.save()
        print(f"Successfully updated password for user '{username}'.")
    else:
        User.objects.create_superuser(username, email, password)
        print(f"Successfully created new superuser '{username}'.")
except Exception as e:
    print(f"Error: {e}")
