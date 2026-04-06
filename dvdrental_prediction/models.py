from django.db import models

# 1. Model Language (Referensi Bahasa Film)
class Language(models.Model):
    name = models.CharField(max_length=20)

    def __str__(self):
        return self.name

# 2. Model Actor (Sesuai Image 1 PPT 11)
class Actor(models.Model):
    first_name = models.CharField(max_length=45)
    last_name = models.CharField(max_length=45)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

# 3. Model Category (Sesuai Image 10 PPT 11)
class Category(models.Model):
    name = models.CharField(max_length=25)
    last_update = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

# 4. Model DVD / Movie (Pusat Data - Sesuai Image 2 & 10 PPT 11)
class DVD(models.Model):
    title = models.CharField(max_length=255)
    genre = models.CharField(max_length=100)  # Genre manual
    release_year = models.IntegerField()
    is_available = models.BooleanField(default=True)
    
    # Relasi One-to-Many ke Language
    language = models.ForeignKey(Language, on_delete=models.CASCADE, null=True)
    
    # Relasi Many-to-Many ke Actor (Melalui FilmActor)
    actors = models.ManyToManyField(Actor, through='FilmActor')
    
    # Relasi Many-to-Many ke Category (Melalui FilmCategory)
    categories = models.ManyToManyField(Category, through='FilmCategory')

    def __str__(self):
        return self.title

# 5. Tabel Perantara Film-Actor (Sesuai Image 3 PPT 11)
class FilmActor(models.Model):
    film = models.ForeignKey(DVD, on_delete=models.CASCADE)
    actor = models.ForeignKey(Actor, on_delete=models.CASCADE)
    last_update = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'film_actor'

# 6. Tabel Perantara Film-Category (Sesuai Image 10 PPT 11)
class FilmCategory(models.Model):
    film = models.ForeignKey(DVD, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    last_update = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'film_category'