# blog/views.py 
from .forms import PostForm, CommentForm 
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from django.contrib.auth import logout # Hanya perlu impor sekali
# Mengimpor model Post dan form yang relevan (asumsi CommentForm juga ada di .forms)
from .models import Post, Comment 
from .forms import PostForm, CommentForm


# --- View untuk Post ---

def post_list(request): 
    """Menampilkan daftar postingan yang sudah dipublikasikan."""
    posts = Post.objects.filter(published_date__lte=timezone.now()).order_by('published_date')
    return render(request, 'blog/post_list.html', {'posts': posts})

def post_detail(request, pk):
    """Menampilkan detail postingan tunggal."""
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})

@login_required 
def post_new(request):
    """Membuat postingan baru (membutuhkan login)."""
    if request.method == "POST":
        form = PostForm(request.POST,request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            # post.published_date = timezone.now() <-- Opsional, jika Anda ingin post langsung terbit.
            # Jika Anda ingin Post disimpan sebagai draft dan dipublikasikan nanti, 
            # hapus baris di atas dan biarkan published_date tetap NULL.
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm()
    return render(request, 'blog/post_edit.html', {'form': form})

@login_required 
def post_edit(request, pk):
    """Mengedit postingan yang sudah ada (membutuhkan login)."""
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            # post.published_date = timezone.now() # Opsi untuk memperbarui tanggal publikasi saat edit
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, 'blog/post_edit.html', {'form': form})

# --- View Autentikasi Kustom ---

def custom_logout(request): 
    """Melakukan logout dan redirect ke halaman utama."""
    logout(request) 
    # Menggunakan nama URL yang jelas (jika ada) atau path mutlak
    return redirect('/')

    # --- View untuk Komentar ---

def add_comment_to_post(request, pk): 
    """Menambahkan komentar ke postingan tertentu."""
    post = get_object_or_404(Post, pk=pk) 
    if request.method == "POST": 
        form = CommentForm(request.POST) 
        if form.is_valid(): 
            comment = form.save(commit=False) 
            comment.post = post 
            # Catatan: Secara default, approved_comment=False (disarankan)
            comment.save() 
            return redirect('post_detail', pk=post.pk) 
    else: 
        form = CommentForm() 
    return render(request, 'blog/add_comment_to_post.html', {'form': form})
