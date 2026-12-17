from django.contrib import admin
from .models import  Category, Item, Tag, Classroom, Student


class ItemInline(admin.TabularInline):
    model = Item
    extra = 1

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name',)
    search_fields = ('name', 'id',)
    ordering = ('id',)
    inlines = (ItemInline,)


class ItemAdmin(admin.ModelAdmin):
    list_display = ( 'name', 'price',)
    ordering = ('price',)
    search_fields = ('name', 'price',)
    autocomplete_fields = ['category',]
    fields = ('name', 'price', 'category', 'description',)




admin.site.register(Item, ItemAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Tag)
admin.site.register(Classroom)
admin.site.register(Student)
