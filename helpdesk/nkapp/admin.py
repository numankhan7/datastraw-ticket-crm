from django.contrib import admin
from .models import Note, Ticket, UserProfile
# Register your models here.

#UserProfile Admin
class UserProfileAdmin(admin.ModelAdmin):
    list_display=['Address', 'City', 'State']
admin.site.register(UserProfile, UserProfileAdmin)


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ['ticket_id', 'customer_name', 'customer_email', 'subject', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['ticket_id', 'customer_name', 'customer_email', 'subject', 'description']
    readonly_fields = ['ticket_id', 'created_at', 'updated_at']


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['ticket', 'created_by', 'created_at']
    search_fields = ['ticket__ticket_id', 'note_text']
    readonly_fields = ['created_at']
