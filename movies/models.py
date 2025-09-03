from django.db import models


# Movie Model
class Movie(models.Model):
    title = models.CharField(max_length=200)
    subdescription = models.TextField()
    description = models.TextField()
    thumbnail = models.ImageField(upload_to="thumbnails/")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# Movie Screenshots (One Movie → Many Screenshots)
class MovieScreenshot(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="screenshots")
    image = models.ImageField(upload_to="screenshots/")

    def __str__(self):
        return f"{self.movie.title} Screenshot"


# DownloadLink
class DownloadLink(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="download_links")
    link_title = models.CharField(max_length=100)  # for example 480p, 720p
    link = models.URLField()

    def __str__(self):
        return f"{self.movie.title} - {self.link_title}"