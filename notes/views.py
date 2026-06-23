from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

from .models import Note
from .forms import NoteForm
from .forms import RegisterForm


def home(request):
    return render(request,'notes/home.html')


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request,user)
            return redirect('note_list')
    else:
        form = RegisterForm()


    return render(request,'notes/register.html',{'form': form})


@login_required
def note_list(request):
    query = request.GET.get('q')
    notes = Note.objects.filter(user=request.user)

    if query:
        notes = notes.filter(title__icontains=query)

    return render(request,'notes/note_list.html',{'notes': notes})


@login_required
def create_note(request):

    if request.method == 'POST':
        form = NoteForm(request.POST)

        if form.is_valid():
            note = form.save(commit=False)

            note.user = request.user
            note.save()

            return redirect('note_list')

    else:
        form = NoteForm()

    return render(request,'notes/note_form.html',{'form': form})


@login_required
def edit_note(request, pk):

    note = get_object_or_404(Note,pk=pk,user=request.user)

    if request.method == 'POST':
        form = NoteForm(request.POST,instance=note)

        if form.is_valid():
            form.save()
            return redirect('note_list')

    else:
        form = NoteForm(instance=note)

    return render(request,'notes/note_form.html',{'form': form})


@login_required
def delete_note(request, pk):

    note = get_object_or_404(Note,pk=pk,user=request.user)

    if request.method == 'POST':
        note.delete()
        return redirect('note_list')

    return render(request,'notes/note_confirm_delete.html',{'note': note})
