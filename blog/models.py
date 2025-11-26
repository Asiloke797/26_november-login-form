
from django.db import models
from users.models import CustomUser


class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    date = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    slug = models.SlugField(max_length=200)

    def __str__(self):
        return self.title
