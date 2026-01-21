from django.contrib import admin
from .models import Poll, Vote, PollOption

@admin.register(Poll)
class PollAdmin(admin.ModelAdmin):
    list_display = ('question', 'poll_type', 'created_by', 'created_at')
    list_filter = ('poll_type', 'created_at')
    search_fields = ('question', 'created_by__username')

@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ('poll', 'user', 'choice')
    list_filter = ('poll', 'user')
    search_fields = ('poll__question', 'user__username')

@admin.register(PollOption)
class PollOptionAdmin(admin.ModelAdmin):
    list_display = ('poll', 'option_text')
    list_filter = ('poll',)
    search_fields = ('poll__question', 'option_text')
