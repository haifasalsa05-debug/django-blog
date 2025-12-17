# project_name/urls.py (Root URL Configuration)

from django.contrib import admin
from django.urls import path, include
# Menggunakan 'auth_views' untuk menghindari konflik dengan 'blog_views'
from django.contrib.auth import views as auth_views 
from blog import views as blog_views
from django.conf import settings 
from django.conf.urls.static import static  

urlpatterns = [
    # Admin site
    path('admin/', admin.site.urls),
    
    # Login menggunakan view bawaan Django
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
    
    # Logout menggunakan view kustom dari aplikasi blog
    path('accounts/logout/', blog_views.custom_logout, name='logout'), 
    
    # Memuat semua URL dari aplikasi 'blog'
    path('', include('blog.urls')),
]

if settings.DEBUG: 
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) 