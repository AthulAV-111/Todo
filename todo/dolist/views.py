from lib2to3.fixes.fix_input import context

from django.shortcuts import render, redirect

# Create your views here.

from django.views import View

from dolist.forms import TodoForm

from dolist.models import TodoList

from dolist.forms import EditTodoForm


class Home(View):
    def get(self,request):
        form_instance=TodoForm()
        t = TodoList.objects.all()
        context={'form':form_instance,'todo':t}

        return render(request,'home.html',context)

    def post(self,request):
        form_instance=TodoForm(request.POST)
        if form_instance.is_valid():
            todo = form_instance.save(commit=False)
            todo.is_complete = False
            form_instance.save()
            return redirect('home')
        t = TodoList.objects.all()
        return render(request, 'home.html', {'form': form_instance, 'todo': t})



class EditTodo(View):
    def get(self,request,i):
        t = TodoList.objects.get(id=i)
        form_instance = EditTodoForm(instance=t)
        context = {'form': form_instance}
        return render(request, 'edittodo.html', context)


    def post(self,request,i):
        if (request.method == "POST"):
            t = TodoList.objects.get(id=i)

            form_instance = EditTodoForm(request.POST, request.FILES, instance=t)
            if form_instance.is_valid():
                form_instance.save()
                return redirect('home')
            else:
                print('error')
                return redirect('home')


class DeleteTodo(View):
    def get(self,request,i):
        t = TodoList.objects.get(id=i)
        t.delete()
        return redirect('home')



