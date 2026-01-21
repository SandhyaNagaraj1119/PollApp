from django.db import models
from django.db import models
from django.contrib.auth.models import User


class Poll(models.Model):
    POLL_TYPES = [
        ('yes_no', 'Yes/No'),
        ('mentioned', 'Mentioned Person'),
        ('checkbox', 'Checkbox'),
    ]
    question = models.CharField(max_length=255)
    poll_type = models.CharField(max_length=20, choices=POLL_TYPES)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_polls')
    mentioned_user = models.ForeignKey(User, on_delete=models.SET_NULL, related_name='mentioned_polls', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question


class PollOption(models.Model):
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE, related_name='options')
    option_text = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.poll.question} - {self.option_text}"



class Vote(models.Model):
    poll = models.ForeignKey('Poll', on_delete=models.CASCADE, related_name='votes')
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    choice = models.CharField(max_length=200) 







