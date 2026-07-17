# models.py
from django.db import models

class ChatSession(models.Model):
    username = models.CharField(max_length=100)
    session_title = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.username} - Session {self.id}"


class ChatMessage(models.Model):
    session = models.ForeignKey(ChatSession,related_name="messages",on_delete=models.CASCADE)
    user_message = models.TextField()
    bot_reply = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


class ChatUser(models.Model):
    username = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username

    


