from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    phone_number = models.CharField(max_length=15, unique=True, null=True)
    is_customer = models.BooleanField(default=False)
    is_vendor = models.BooleanField(default=False)
    is_rider = models.BooleanField(default=False)

    # Avoid conflicts with default User model
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='custom_user_groups',
        blank=True,
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='custom_user_permissions',
        blank=True,
    )
