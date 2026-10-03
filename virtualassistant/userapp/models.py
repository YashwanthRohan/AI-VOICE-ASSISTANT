# Create your models here.
from django.db import models
from django.contrib.auth.models import User
class CommandHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,related_name='command_history')
    command = models.CharField(max_length=255)
    action = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes=[models.Index(fields=['user', 'created_at'], name='history_user_time_idx'), 
                 models.Index(fields=['action'], name='history_action_idx')]

    def __str__(self):
        return self.command
