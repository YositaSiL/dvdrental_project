from django.urls import path
from . import views

urlpatterns = [
    # Halaman Utama & About
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    
    # Halaman Prediksi SVM
    path('predict/', views.predict, name='predict'),
    
    # Halaman Daftar Film (PostgreSQL)
    path('movie-list/', views.movie_list, name='movie_list'),
    
    # Path Detail Film (Penting untuk Relasi Many-to-Many)
    # <int:dvd_id> digunakan untuk menangkap ID film yang diklik
    path('movie/<int:dvd_id>/', views.movie_detail, name='movie_detail'),
    
    # Path Hasil Pencarian Aktor
    path('search/', views.search_result, name='search_result'),
]