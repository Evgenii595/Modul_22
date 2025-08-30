from django.contrib import admin
from .models import Post, Category, Author, Comment

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'subscribers_count', 'subscribers_list']
    search_fields = ['name']
    filter_horizontal = ['subscribers']
    
    def subscribers_count(self, obj):
        return obj.subscribers.count()
    subscribers_count.short_description = 'Количество подписчиков'
    
    def subscribers_list(self, obj):
        subscribers = obj.subscribers.all()[:5]  # Показываем первые 5
        if subscribers:
            return ', '.join([f"{sub.username} ({sub.email})" for sub in subscribers])
        return 'Нет подписчиков'
    subscribers_list.short_description = 'Подписчики (первые 5)'

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['user', 'rating']
    search_fields = ['user__username', 'user__email']

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'post_type', 'created_at', 'rating']
    list_filter = ['post_type', 'created_at', 'categories']
    search_fields = ['title', 'text']

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['post', 'user', 'created_at', 'rating']
    list_filter = ['created_at', 'rating']
    search_fields = ['text', 'user__username']
