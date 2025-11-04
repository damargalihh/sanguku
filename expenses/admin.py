from django.contrib import admin
from .models import Expense

@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('date', 'category', 'amount', 'user', 'description')
    list_filter = ('category', 'date', 'user')
    search_fields = ('description', 'category')
    date_hierarchy = 'date'
    ordering = ('-date', '-id')
    
    fieldsets = (
        ('Informasi Pengeluaran', {
            'fields': ('user', 'category', 'amount', 'date')
        }),
        ('Detail Tambahan', {
            'fields': ('description',),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(user=request.user)

# Kustomisasi Admin Site
admin.site.site_header = "Sanguku Admin Panel"
admin.site.site_title = "Sanguku Admin"
admin.site.index_title = "Kelola Data Pengeluaran"