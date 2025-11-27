# media_app/models.py
from django.db import models

class Music(models.Model):
    title = models.CharField(max_length=200)
    artist = models.CharField(max_length=200, blank=True)

    # Thumbnail for music video (the image you will click)
    cover_image = models.ImageField(upload_to='covers/', blank=True, null=True)

    # NEW: YouTube link for music video
    youtube_url = models.URLField(blank=True, null=True)

    # Optional: local audio file (not needed for YouTube mode)
    audio_file = models.FileField(upload_to='music/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    # Convert watch?v= → embed/ for YouTube modal
    def embed_url(self):
        if self.youtube_url:
            return self.youtube_url.replace("watch?v=", "embed/")
        return ""


class Video(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    thumbnail = models.ImageField(upload_to='thumbnails/', blank=True, null=True)

    # YouTube movie link
    youtube_url = models.URLField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    # convert watch?v= → embed/
    def embed_url(self):
        if self.youtube_url:
            return self.youtube_url.replace("watch?v=", "embed/")
        return ""
    
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.email})"
