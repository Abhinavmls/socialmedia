from django.contrib import admin
from django.utils.html import mark_safe
from .models import Profile, Post, likepost,Followers
from django.contrib import admin
from django.utils.html import format_html
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('user', 'caption', 'created_at', 'image_tag')

    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 100px;"/>', obj.image.url)
        return "No Image"

    image_tag.short_description = 'Image Preview'


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'bio', 'location', 'profilepic_tag']
    readonly_fields = ['profilepic_tag']

    fields = ('user', 'profilepic', 'profilepic_tag', 'bio', 'location')  

    def profilepic_tag(self, obj):
        if obj.profilepic and hasattr(obj.profilepic, 'url'):
            return mark_safe(f'<img src="{obj.profilepic.url}" width="100" height="100" style="object-fit:cover;"/>')
        return "No Image"
    profilepic_tag.short_description = 'Current Profile Picture'

admin.site.register(likepost)  # Register the likepost model as well

admin.site.register(Followers)