from django.db import models
from django.contrib.auth.models import User
import uuid
from uuid import uuid4
from datetime import datetime
from django.utils.html import format_html
# Create your models here.

class Profile(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    bio = models.TextField(max_length=500,default="",blank=True)
    profilepic = models.ImageField(upload_to='profilepics/',default="images/defaultimg.jpg")
    location = models.CharField(max_length=100,default="",blank=True)

    def __str__(self):
        return self.user.username

class Post(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='post_images/')
    caption = models.TextField(max_length=500,default="",blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    no_of_likes = models.IntegerField(default=0)

    def __str__(self):
        return self.user.username

    def image_tag(self):
        if self.image:
            return format_html('<img src="{}" width="100"/>'.format(self.image.url))
        return "No Image"
    image_tag.short_description = "Uploaded Image"
    
class likepost(models.Model):
    post_id = models.CharField(max_length=500)
    username = models.CharField(max_length=100)  # username of the user who liked the post

    def __str__(self):
        return self.username
    
    
from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=User)
def create_or_update_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
    else:
        # ensure profile exists for older users too
        Profile.objects.get_or_create(user=instance)
        
class Followers(models.Model):
    follower = models.ForeignKey(User, on_delete=models.CASCADE, related_name='following')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='followers')

    def __str__(self):
        return f"{self.follower.username} follows {self.user.username}"
