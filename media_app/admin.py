from django.contrib import admin
from .models import Music, Video
from .models import ContactMessage

@admin.register(Music)
class MusicAdmin(admin.ModelAdmin):
    list_display = ("title", "artist", "created_at")
    search_fields = ("title", "artist")


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at")
    search_fields = ("title", "description")
    

admin.site.register(ContactMessage)
    
