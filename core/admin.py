from traceback import format_tb
from django.contrib import admin
from .models import LeaveRequest

@admin.register(LeaveRequest)
class LeaveRequestAdmin(admin.ModelAdmin):
    list_display = ('user', 'leave_type', 'start_date', 'end_date', 'status', 'created_at')
    list_filter = ('leave_type', 'status', 'created_at')
    search_fields = ('user__username', 'reason')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)

    # Optional: color-code status in admin list view
    def status_colored(self, obj):
        if obj.status == 'APPROVED':
            color = 'green'
        elif obj.status == 'REJECTED':
            color = 'red'
        else:
            color = 'orange'
        return format_tb('<strong style="color:{};">{}</strong>', color, obj.status)
    status_colored.short_description = 'Status'
