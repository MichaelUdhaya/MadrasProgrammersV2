from django.contrib import admin
from .models import Service, NewsLetters, Messages


admin.site.register(Messages)
admin.site.register(Service)
admin.site.register(NewsLetters)