from django.conf import settings
from django.db import models
from django.utils import timezone
from tinymce.models import HTMLField

# --- Model Post ---
class Post(models.Model):
    """
    Model untuk menyimpan informasi postingan blog.
    """
    # Hubungan One-to-Many dengan User bawaan Django
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    
    # Field Postingan
    title = models.CharField(max_length=200)
    text = HTMLField()
    
    # Field Waktu
    created_date = models.DateTimeField(default=timezone.now)
    published_date = models.DateTimeField(blank=True, null=True)
    header_image = models.ImageField(upload_to='post_images/', blank=True, null=True) 

    def publish(self):
        """Menyetel tanggal publikasi dan menyimpan Post."""
        self.published_date = timezone.now()
        self.save()

    def __str__(self):
        """Representasi string dari Post."""
        return self.title

# --- Model Comment ---
class Comment(models.Model):
    """
    Model untuk menyimpan komentar terkait postingan blog.
    """
    # Hubungan Many-to-One dengan Post
    post = models.ForeignKey(
        'blog.Post', 
        on_delete=models.CASCADE,
        related_name='comments' # Memberi nama yang jelas untuk relasi terbalik (Post -> Comment)
    )
    
    # Field Komentar
    author = models.CharField(max_length=200)
    text = models.TextField()
    
    # Field Waktu & Status
    created_date = models.DateTimeField(default=timezone.now)
    approved_comment = models.BooleanField(default=False)

    def approve(self):
        """Menyetel komentar menjadi disetujui dan menyimpan Comment."""
        self.approved_comment = True
        self.save()

    def __str__(self):
        """Representasi string dari Comment (menampilkan sebagian teks)."""
        return self.text