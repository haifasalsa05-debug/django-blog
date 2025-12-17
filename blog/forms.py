from django import forms
from .models import Post, Comment

# --- PostForm ---
class PostForm(forms.ModelForm):
    """
    Formulir untuk membuat atau mengedit Postingan.
    """
    class Meta:
        # Mengaitkan formulir ini dengan model Post
        model = Post
        # Menentukan field mana yang akan dimasukkan dalam formulir
        fields = ('title', 'text', 'header_image',)


# --- CommentForm ---
class CommentForm(forms.ModelForm):
    """
    Formulir untuk mengirimkan Komentar.
    """
    class Meta:
        # Mengaitkan formulir ini dengan model Comment
        model = Comment
        # Menentukan field mana yang akan dimasukkan dalam formulir
        fields = ('author', 'text',)
        