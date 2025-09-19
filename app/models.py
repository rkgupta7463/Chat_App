from django.db import models
from django.contrib.auth.models import AbstractUser,BaseUserManager



class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("The Email field must be set")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        return self.create_user(email, password, **extra_fields)

    def get_by_natural_key(self, email):
        return self.get(email=email)


class ActiveUserManager(CustomUserManager):
    def get_queryset(self):
        return super().get_queryset().filter(is_active=True)



# Create your models here.
class UserProfile(AbstractUser):
    full_name=models.CharField(max_length=150)
    
    email = models.EmailField(unique=True)  # Make email unique
    phone_number = models.CharField(max_length=15, blank=True, null=True)  # Example custom field
    is_active=models.BooleanField(default=True)

    created_at=models.DateTimeField(auto_now=True)
    updated_at=models.DateTimeField(auto_now_add=True)

    objects = CustomUserManager()  
    active = ActiveUserManager()     # Custom manager

    REQUIRED_FIELDS = ['full_name']  # Fields required when creating a superuser
    USERNAME_FIELD = 'email'  # Default username field (can be changed to 'email')

    def __str__(self):
        return f"{self.full_name}"

class ChatSession(models.Model):
    user1 = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='chats_started')
    user2 = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='chats_received')

    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user1', 'user2')  # Prevent duplicate chat sessions between same users

    def __str__(self):
        return f"Chat between {self.user1.full_name} and {self.user2.full_name}"

    def get_participants(self):
        return [self.user1, self.user2]

class UsersMessages(models.Model):  
    chat = models.ForeignKey(ChatSession, on_delete=models.CASCADE, related_name='messages')
    replied_by=models.ForeignKey(UserProfile,on_delete=models.CASCADE,related_name="replied_by")
    replied_to=models.ForeignKey(UserProfile,on_delete=models.CASCADE,related_name="replied_to")
    text_message=models.TextField()
    files_message=models.FileField(upload_to="message/file/",null=True,blank=True)
    viewed=models.BooleanField(default=False)

    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Replied by {self.replied_by.full_name} to {self.replied_to.full_name}"
