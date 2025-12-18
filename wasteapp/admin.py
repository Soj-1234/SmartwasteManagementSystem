'''from django.contrib import admin

# Register your models here.
#from django.contrib import admin
from .models import WasteBin

@admin.register(WasteBin)
class WasteBinAdmin(admin.ModelAdmin):
    list_display = ('bin_id','location','fill_level','status','updated_at')'''

'''from django.contrib import admin
from .models import Bin, History

admin.site.register(Bin)
admin.site.register(History)'''

'''from django.contrib import admin
from .models import Bin, BinHistory, WasteReport

@admin.register(Bin)
class BinAdmin(admin.ModelAdmin):
    list_display = ('bin_id','location','waste_type','fill_level','predict_fill_days')

@admin.register(BinHistory)
class BinHistoryAdmin(admin.ModelAdmin):
    list_display = ('bin','fill_level','updated_at')

@admin.register(WasteReport)
class WasteReportAdmin(admin.ModelAdmin):
    list_display = ('location','reported_at','image')'''

from django.contrib import admin
from .models import Bin, BinHistory, WasteReport

@admin.register(Bin)
class BinAdmin(admin.ModelAdmin):
    list_display = ('bin_id', 'location', 'waste_type', 'fill_level', 'score', 'last_cleaned')
    search_fields = ('bin_id', 'location',)
    list_filter = ('waste_type',)

@admin.register(BinHistory)
class BinHistoryAdmin(admin.ModelAdmin):
    list_display = ('bin', 'fill_level', 'score', 'updated_at')
    list_filter = ('bin',)

@admin.register(WasteReport)
class WasteReportAdmin(admin.ModelAdmin):
    list_display = ('location', 'waste_type', 'date', 'resolved')
    readonly_fields = ('image_tag',)
    def image_tag(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" width="200" />'
        return '(no image)'
    image_tag.allow_tags = True
    image_tag.short_description = 'Image Preview'



