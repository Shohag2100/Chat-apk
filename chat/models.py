from django.db import models

class ChatMessage(models.Model):
    username = models.CharField(max_length=100)  # Store user name (or any identifier)
    message = models.TextField()  # Store the actual chat message
    created_at = models.DateTimeField(auto_now_add=True)  # Store the timestamp of the message

    def __str__(self):
        return f"{self.username}: {self.message[:20]}"
