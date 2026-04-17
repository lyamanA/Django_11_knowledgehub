"notes/views.py"
from django.http import HttpResponse, HttpRequest
from django.shortcuts import render,redirect
from django.views.generic import TemplateView
from django.urls import reverse

from . import data
from .forms import ContactForm, FeedbackForm, NoteForm

from datetime import datetime

class AboutPageView(TemplateView):
    template_name = 'notes/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["project_name"] = "Knowledge Hub"
        context["author"] = "Nadir Zamanov"
        return context


def home(request: HttpRequest) -> HttpResponse:
    return render(request, "notes/home.html")


# def about(request: HttpRequest) -> HttpResponse:
#     context = {
#         "project_name": "Knowledge Hub",
#         "author": "Nadir Zamanov",
#     }
#     return render(request, "notes/about.html", context)


def notes_list(request: HttpRequest) -> HttpResponse:
    return render(request, "notes/notes_list.html",
                  {"page_title": "Notes List", "notes": data.TEMP_NOTES})


def note_detail(request: HttpRequest, note_id: int) -> HttpResponse:
    note = next((item for item in data.TEMP_NOTES if item["id"] == note_id), None)
    return render(request, "notes/note_detail.html", {"note": note})

def contact_view(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            print("Contact form submitted:", form.cleaned_data)
            return redirect('notes:contact_success') # Перенаправляем на страницу успеха
    else:
        form = ContactForm()
    return render(request, 'notes/contact.html', {'form': form})

def contact_success_view(request: HttpRequest) -> HttpResponse:
    return render(request, 'notes/contact_success.html')


def feedback_view(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            print("Contact form submitted:", form.cleaned_data)
            return redirect('contact_success')
    else:
        form = ContactForm()
    return render(request, 'notes/contact.html', {'form': form})

def create_note_view(request: HttpRequest) -> HttpResponse:
    success_message = None
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            new_id = len(data.TEMP_NOTES) + 1
            new_note = {
                "id": new_id,
                "title": form.cleaned_data['title'],
                "content": form.cleaned_data['content'],
                "category": form.cleaned_data['category'],
                "tags": [tag.strip() for tag in form.cleaned_data['tags'].split(',')] if form.cleaned_data['tags'] else [],
                "created_at": datetime.now().strftime("%Y-%m-%d"),
            }
            data.TEMP_NOTES.append(new_note)
            success_message = "Note created successfully!"
            form = NoteForm()
    else:
        form = NoteForm()
    return render(request, 'notes/create_note.html', {'form': form, 'success_message': success_message})