from django.contrib import admin
from .models import Student, Attendance,Notification
from django.contrib.admin.models import LogEntry

admin.site.register(Student)
admin.site.register(Attendance)
admin.site.register(Notification)
@admin.register(LogEntry)
class LogEntryAdmin(admin.ModelAdmin):

    list_display = (
        'action_time',
        'user',
        'content_type',
        'object_repr',
        'action_flag',
    )

    actions = ['delete_selected_history']

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    @admin.action(description="Delete selected history")
    def delete_selected_history(self, request, queryset):
        count = queryset.count()
        queryset.delete()

        self.message_user(
            request,
            f"{count} history records deleted successfully."
        )
