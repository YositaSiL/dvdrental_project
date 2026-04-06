import joblib
import os
from django.shortcuts import render, get_object_or_404
from django.conf import settings
from django.db import models
from .models import DVD, Actor, Category
from .forms import MovieSearchForm

# Path otomatis ke file model SVM
MODEL_PATH = os.path.join(settings.BASE_DIR, 'dvdrental_prediction', 'svm_model.sav')

def home(request):
    dvds = DVD.objects.all()
    return render(request, 'dvdrental_prediction/home.html', {'dvds': dvds})

def about(request):
    return render(request, 'dvdrental_prediction/about.html')

def movie_list(request):
    movies = DVD.objects.select_related('language').all()
    form = MovieSearchForm() 
    return render(request, 'dvdrental_prediction/movie_list.html', {
        'movies': movies,
        'form': form
    })

def movie_detail(request, dvd_id):
    dvd = get_object_or_404(DVD, pk=dvd_id)
    return render(request, 'dvdrental_prediction/movie_detail.html', {'dvd': dvd})

# --- HASIL PENCARIAN DENGAN LOGIKA NAMA LENGKAP ---
def search_result(request):
    query_name = request.GET.get('actor_name', '').strip()
    query_category = request.GET.get('category', '')

    results = DVD.objects.all()

    # Logika Baru: Memecah nama agar "Lou Xi Hang" bisa ditemukan
    if query_name:
        name_parts = query_name.split() # Memecah jadi ['Lou', 'Xi', 'Hang']
        q_objects = models.Q()
        
        for part in name_parts:
            # Mencari setiap bagian kata di first_name ATAU last_name
            q_objects |= models.Q(actors__first_name__icontains=part)
            q_objects |= models.Q(actors__last_name__icontains=part)
            
        results = results.filter(q_objects)
    
    if query_category:
        results = results.filter(categories__id=query_category)

    results = results.distinct()

    # Cek di CMD untuk memastikan datanya keluar
    print(f"\n--- DEBUG PENCARIAN ---")
    print(f"Input User: '{query_name}'")
    print(f"Jumlah Ditemukan: {results.count()} film")
    print(f"-----------------------\n")

    return render(request, 'dvdrental_prediction/search_result.html', {
        'form': MovieSearchForm(request.GET),
        'results': results,
        'query': query_name
    })

def predict(request):
    hasil = None
    if request.method == 'POST':
        judul = request.POST.get('judul')
        genre = request.POST.get('genre')
        tahun_str = request.POST.get('tahun')
        
        if judul and genre and tahun_str:
            try:
                tahun = int(tahun_str)
                genre_map = {'Action': 0, 'Comedy': 1, 'Drama': 2}
                genre_n = genre_map.get(genre, 0)
                
                if os.path.exists(MODEL_PATH):
                    model = joblib.load(MODEL_PATH)
                    prediction = model.predict([[genre_n, tahun]])
                    
                    if prediction[0] == 1:
                        hasil = f"Berdasarkan pola data SVM, DVD '{judul}' diprediksi akan menjadi SANGAT POPULER."
                    else:
                        hasil = f"Berdasarkan pola data SVM, DVD '{judul}' diprediksi akan memiliki minat SEWA STANDAR."
                else:
                    hasil = "Sistem gagal memuat model AI."
            except ValueError:
                hasil = "Format tahun harus berupa angka."
        else:
            hasil = "Silakan isi semua form terlebih dahulu."
            
    return render(request, 'dvdrental_prediction/predict.html', {'result': hasil})