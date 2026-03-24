from django.contrib import admin
from .models import Blog, Comment

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'created_at')
    filter_horizontal = ('likes', 'dislikes')
    readonly_fields = ('created_at',)

    def get_fields(self, request, obj=None):
        if obj:  # edit page
            return (
                'user',
                'title',
                'content',
                'category',
                'image',
                'likes',
                'dislikes',
                'created_at',
            )
        # add page
        return (
            'user',
            'title',
            'content',
            'category',
            'image',
        )

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'blog', 'text')
