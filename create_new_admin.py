import os
import django
from django.contrib.auth import get_user_model

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'disaster_project.settings')
django.setup()

User = get_user_model()
# New credentials
username = 'newadmin'
email = 'newadmin@example.com'
password = 'newpassword'

try:
    if User.objects.filter(username=username).exists():
        print(f"User '{username}' already exists. Reseting password...")
        user = User.objects.get(username=username)
        user.set_password(password)
        user.save()
        print(f"Successfully updated password for '{username}'.")
    else:
        User.objects.create_superuser(username, email, password)
        print(f"Successfully created new superuser '{username}'.")
except Exception as e:
    print(f"Error: {e}")
