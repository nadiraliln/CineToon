from django.contrib import admin
from .models import Movie, MovieScreenshot, DownloadLink


# Inline for Movie Screenshots
class MovieScreenshotInline(admin.TabularInline):   # ya StackedInline use kar sakte ho
    model = MovieScreenshot
    extra = 3    # default 3 screenshots fields show karega


# Inline for Download Links
class DownloadLinkInline(admin.TabularInline):
    model = DownloadLink
    extra = 2    # default 2 download links fields show karega


# Movie Admin
@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')   # list view me ye dikhai dega
    inlines = [MovieScreenshotInline, DownloadLinkInline]   # Movie ke andar directly add kar sakte ho
    search_fields = ('title',)               # search option add
    list_filter = ('created_at',)            # filter option add


# Agar alag se bhi dikhana chahte ho
@admin.register(MovieScreenshot)
class MovieScreenshotAdmin(admin.ModelAdmin):
    list_display = ('movie', 'image')


@admin.register(DownloadLink)
class DownloadLinkAdmin(admin.ModelAdmin):
    list_display = ('movie', 'link_title', 'link')