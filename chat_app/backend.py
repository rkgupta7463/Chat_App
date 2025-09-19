# users/backend.py
from django.contrib.auth.backends import BaseBackend
from django.contrib.auth.hashers import check_password
from app.models import UserProfile

class EmailOrPhoneBackend(BaseBackend):
    """
    Authenticate using either email or phone number + password.
    """

    def authenticate(self, request, username=None, password=None, **kwargs):
        try:
            # Check if input is email or phone
            user = UserProfile.objects.filter(email=username).first() \
                or UserProfile.objects.filter(phone_number=username).first()
            
            if user and check_password(password, user.password):
                return user
        except UserProfile.DoesNotExist:
            return None
        return None

    def get_user(self, user_id):
        try:
            return UserProfile.objects.get(pk=user_id)
        except UserProfile.DoesNotExist:
            return None