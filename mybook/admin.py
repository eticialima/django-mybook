from django.contrib import admin
from mybook.models import Book, BookFiles 

class BookFilesInline(admin.StackedInline):
    model = BookFiles
    extra = 0
    min_num = 0


class BookAdmin(admin.ModelAdmin):
    inlines = (BookFilesInline,)
    
admin.site.register(Book, BookAdmin)

# Register your models here.
# admin.site.register(Book)
# admin.site.register(BookFiles)