from django import forms
from django.core.exceptions import ValidationError

class ContactForm(forms.Form):
    name = forms.CharField(label='Name', max_length=100, min_length=5)
    email = forms.EmailField(label='Email')
    message = forms.CharField(label='Message', widget=forms.Textarea)


class FeedbackForm(forms.Form):
    subject = forms.CharField(max_length=100, min_length=5, required=True)
    message = forms.CharField(widget=forms.Textarea, min_length=5)


# NoteForm, как мы обсуждали
class NoteForm(forms.Form):
    CATEGORY_CHOICES = [
        ('study', 'Study'),
        ('work', 'Work'),
        ('personal', 'Personal'),
    ]

    title = forms.CharField(max_length=200, label='Note Title')
    content = forms.CharField(widget=forms.Textarea, label='Note Content')
    category = forms.ChoiceField(choices=CATEGORY_CHOICES, label='Category')
    tags = forms.CharField(
        max_length=200,
        required=False,
        label='Tags (comma-separated)',
        help_text="e.g., Python, Django, Web"
    )

    def clean_title(self):
        title = self.cleaned_data['title']
        if title.lower().startswith('test'):
            raise ValidationError("Title cannot start with 'test'.")
        return title
