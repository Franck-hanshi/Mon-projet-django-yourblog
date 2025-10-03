import os
from django.db import models
from django.contrib.auth.models import User
from django.dispatch import receiver
from django.db.models.signals import pre_delete
# 3 on creer un model administrative et un model post.
STATUS = ((0,"Draft"), (1,"published"))

class post(models.Model):
    title = models.CharField(max_length=200, unique= True)
    slug = models.SlugField(max_length=200, unique= True) # urls que l'utilisateur vas entre pour voir le detaille de votre artcle
    author = models.ForeignKey(User , on_delete=models.CASCADE, related_name='blog_posts')  #grace a ce champ si on supprimer un utilisateur il vas ce supprimer automatiquement au lieu de le faire manuellement                                              # sa permete d'assosier le model user au post
    Created_on = models.DateTimeField(auto_now_add=True) #ici on vas nous affiche le champ de la date au quel l'article a etait publie
    updated_on = models.DateTimeField(auto_now=True) #la date de mise a jour
    content = models.TextField()  #le contenue de notre article
    status= models.IntegerField(choices=STATUS, default=0)
    image = models.ImageField(upload_to='post_image/',null=True, blank=True)  # associe une image

    #on ajouter maintenant le Meta date

    class Meta:
        ordering = ['-Created_on'] #ici on ajouter le nouveau article au debut

    def __str__(self):
       return self.title
    

    #pour quarantire que l'image c'est supprimer quand on vas supprimer un article on devrait faire
@receiver(pre_delete , sender=post)
def delete_post_image(sender, instance, **kwargs):
        if instance.image:
            if os.path.isfile(instance.image.path):
                os.remove(instance.image.path)