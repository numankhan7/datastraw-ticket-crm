from django.db import models
from django.contrib.auth.models import User

# UserProfile Model
class UserProfile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,null=True)
    Address=models.CharField(max_length=100)
    City=models.CharField(max_length=100)
    State=models.CharField(max_length=100)

    def __str__(self):
        return self.user.username if self.user else "User profile"


class Ticket(models.Model):
    STATUS_OPEN = 'Open'
    STATUS_IN_PROGRESS = 'In Progress'
    STATUS_CLOSED = 'Closed'

    STATUS_CHOICES = [
        (STATUS_OPEN, STATUS_OPEN),
        (STATUS_IN_PROGRESS, STATUS_IN_PROGRESS),
        (STATUS_CLOSED, STATUS_CLOSED),
    ]

    ticket_id = models.CharField(max_length=20, unique=True, editable=False)
    customer_name = models.CharField(max_length=100)
    customer_email = models.EmailField()
    subject = models.CharField(max_length=150)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_OPEN)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.ticket_id:
            last_ticket = Ticket.objects.order_by('-id').first()
            next_id = 1 if last_ticket is None else last_ticket.id + 1
            self.ticket_id = f'TKT-{next_id:03d}'
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.ticket_id} - {self.subject}'


class Note(models.Model):
    ticket = models.ForeignKey(Ticket, related_name='notes', on_delete=models.CASCADE)
    note_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f'Note for {self.ticket.ticket_id}'
