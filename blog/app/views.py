from django.shortcuts import render
# 6 crer une vue pour notre page d'accueil
from django.views import generic
from .models import post

class postlist(generic.ListView):
    queryset = post.objects.filter(status=1).order_by('-Created_on')
    template_name= 'index.html'

# pour le detaille de articles

class DetailView(generic.DetailView):
    model =post
    template_name = 'post_details.html'