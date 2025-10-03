from django.contrib import admin
#4 importe notre models Post est donne une autorisation a l'administration d'administre notre model post Register your models here.
from .models import post 

# 5 rendre notre page d'administration tres interessente
class postAdmin(admin.ModelAdmin):
     list_display =('title' , 'slug', 'status', 'Created_on')
     list_filter= ('status',) # filtre nos article en fonction de nos statut
     search_fields= ['title','content'] #champs de recherchr

admin.site.register(post,postAdmin)

