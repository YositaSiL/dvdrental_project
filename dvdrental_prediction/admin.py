# dvdrental_prediction/admin.py
from django.contrib import admin
from .models import Language, Actor, Category, DVD, FilmActor, FilmCategory

admin.site.register(Language)
admin.site.register(Actor)
admin.site.register(Category)
admin.site.register(DVD)
admin.site.register(FilmActor)
admin.site.register(FilmCategory)