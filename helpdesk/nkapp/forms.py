from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Note, Ticket, UserProfile

# LoginForm
class LoginForm(forms.Form):
    username = forms.CharField(label='Username',widget=forms.TextInput(attrs={'class': 'form-control'}))
    password = forms.CharField(label='Password',widget=forms.PasswordInput(attrs={'class': 'form-control'}))

#RegisterForm
class RegisterForm (UserCreationForm):
    first_name=forms.CharField(label='First Name', widget=forms.TextInput(attrs={'class': 'form-control'}))
    last_name=forms.CharField(label='Last Name', widget=forms.TextInput(attrs={'class': 'form-control'}))
    username=forms.CharField(label='Username', widget=forms. TextInput(attrs={'class': 'form-control'}))
    email=forms.EmailField(label='Email Address', widget=forms.TextInput(attrs={'class': 'form-control'}))
    password1=forms.CharField(label='Password', widget=forms.PasswordInput (attrs={'class': 'form-control'}))
    password2=forms.CharField(label='Confirm Password', widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    class Meta:
       model=User
       fields=('first_name', 'last_name', 'username', 'email', 'password1', 'password2')

#UserprofileForm
class UserprofileForm (forms.ModelForm):
    Address=forms.CharField(label='Address', widget=forms.TextInput(attrs={'class': 'form-control'}))
    City=forms.CharField(label='City', widget=forms.TextInput(attrs={'class': 'form-control'}))
    State=forms.CharField(label='State', widget=forms. TextInput(attrs={'class': 'form-control'}))
    
    class Meta:
       model=UserProfile
       fields=('Address', 'City', 'State')


class TicketForm(forms.ModelForm):
    customer_name = forms.CharField(label='Customer Name', widget=forms.TextInput(attrs={'class': 'form-control'}))
    customer_email = forms.EmailField(label='Customer Email', widget=forms.EmailInput(attrs={'class': 'form-control'}))
    subject = forms.CharField(label='Issue Title', widget=forms.TextInput(attrs={'class': 'form-control'}))
    description = forms.CharField(label='Description', widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5}))

    class Meta:
        model = Ticket
        fields = ('customer_name', 'customer_email', 'subject', 'description')


class TicketUpdateForm(forms.ModelForm):
    status = forms.ChoiceField(choices=Ticket.STATUS_CHOICES, widget=forms.Select(attrs={'class': 'form-select'}))

    class Meta:
        model = Ticket
        fields = ('status',)


class NoteForm(forms.ModelForm):
    note_text = forms.CharField(
        label='Add Note',
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Add an internal update or customer note'})
    )

    class Meta:
        model = Note
        fields = ('note_text',)
