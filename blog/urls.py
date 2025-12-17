from django.urls import path
from . import views

urlpatterns = [
    # Daftar Postingan
    path('', views.post_list, name='post_list'),
    
    # Detail Postingan (Menggunakan path converter <int:pk>)
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    
    # Postingan Baru
    path('post/new/', views.post_new, name='post_new'),
    
    # Edit Postingan
    path('post/<int:pk>/edit/', views.post_edit, name='post_edit'),
    
    # Tambah Komentar ke Postingan
    path('post/<int:pk>/comment/', views.add_comment_to_post, name='add_comment_to_post'),
]