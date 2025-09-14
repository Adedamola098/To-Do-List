from django.shortcuts import render, redirect, get_object_or_404
from .models import to_do
from .forms import to_doForm

def to_do_list(request):
    todos = to_do.objects.all().order_by('-time')

    if request.method == 'POST':
        form = to_doForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = to_doForm()

    context = {
        "to_do": todos,
        "form": form
    }
    return render(request, 'pages/Home.html', context)


def edit_task(request, id):
    task = get_object_or_404(to_do, id=id)
    if request.method == 'POST':
        form = to_doForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('home')  
    else:
        form = to_doForm(instance=task) 
        context = {
            'form': form, 
            'task': task
        }
    return render(request, 'pages/edit.html',context )


def delete_task( id):
    task = get_object_or_404(to_do, id=id)
    task.delete()
    return redirect('home')
