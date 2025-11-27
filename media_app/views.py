from django.shortcuts import render, redirect, get_object_or_404
from .models import Music, Video, ContactMessage
from .forms import ContactForm


# ----------------------------------------------------------
# HOME PAGE (Show only 4 items each)
# ----------------------------------------------------------
def home(request):
    music = Music.objects.all().order_by('-created_at')[:4]
    videos = Video.objects.all().order_by('-created_at')[:4]
    return render(request, 'home.html', {
        'music': music,
        'videos': videos,
    })


# ----------------------------------------------------------
# MUSIC PAGE (Full List)
# ----------------------------------------------------------
def music_list(request):
    music = Music.objects.all().order_by('-created_at')
    return render(request, "music_list.html", {"music": music})


# ----------------------------------------------------------
# VIDEO LIST PAGE (Full List)
# ----------------------------------------------------------
def video_list(request):
    videos = Video.objects.all().order_by('-created_at')
    return render(request, "video_list.html", {"videos": videos})


# ----------------------------------------------------------
# VIDEO DETAIL PAGE (Netflix-style)
# ----------------------------------------------------------
def video_detail(request, video_id):
    video = get_object_or_404(Video, id=video_id)
    return render(request, "video_detail.html", {"video": video})


# ----------------------------------------------------------
# CONTACT FORM PAGE
# ----------------------------------------------------------
def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("contact_success")
    else:
        form = ContactForm()

    return render(request, "contact.html", {"form": form})


# ----------------------------------------------------------
# CONTACT SUCCESS PAGE
# ----------------------------------------------------------
def contact_success(request):
    return render(request, "contact_success.html")
