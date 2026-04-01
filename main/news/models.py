from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return  f"{self.name}"


class News(models.Model):
    title = models.CharField(max_length=200)
    contet = models.TextField()
    image = models.ImageField(upload_to="news_images/")
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.CharField(max_length=100)
    views = models.IntegerField(default=0)
    category =  models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.title