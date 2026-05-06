from django import forms
from .models import ContactFuter, Contact


class ContactFuterForm(forms.ModelForm):
    class Meta:
        model = ContactFuter
        fields = ['name', 'phone', 'email', 'message']


class ContactForm(forms.ModelForm):
    agreed = forms.BooleanField(required=True, label='Согласен с политикой конфиденциальности')

    class Meta:
        model = Contact
        fields = ['full_name', 'phone_number', 'email', 'reason', 'message', 'agreed']