import os
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = "Create the Render superuser if it does not already exist."

    def handle(self, *args, **options):
        username = os.environ.get("DJANGO_SUPERUSER_USERNAME")

        if not username:
            raise CommandError("DJANGO_SUPERUSER_USERNAME is missing.")

        User = get_user_model()

        if User.objects.filter(username=username).exists():
            self.stdout.write("The administrator already exists.")
            return

        email = os.environ.get("DJANGO_SUPERUSER_EMAIL")
        password = os.environ.get("DJANGO_SUPERUSER_PASSWORD")

        if not email or not password:
            raise CommandError("Administrator email or password is missing.")

        User.objects.create_superuser(
            username=username,
            email=email,
            password=password,
        )

        self.stdout.write(
            self.style.SUCCESS("Administrator created successfully.")
        )