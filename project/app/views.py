from django.shortcuts import get_object_or_404, render
from .models import Blogs
from .forms import BlogForm, UserRegistrationForm
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required 
from django.contrib.auth import login
from django.db.models import Q

# Create your views here.

def index(request):
    return render (request, "index.html")

def blog_list(request):
    blogs = Blogs.objects.all().order_by('-created_at')
    return render(request, 'blog_list.html', {'blogs': blogs})

@login_required
def create_blog(request):
    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            blog = form.save(commit=False)
            blog.user = request.user
            blog.save()
            return redirect('blog_list')
    else:
        form = BlogForm()
    return render(request, 'create_blog.html', {'form': form})


@login_required
def blog_edit(request, blog_id):
    blog = get_object_or_404(Blogs, id=blog_id, user=request.user)

    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES, instance=blog)
        if form.is_valid():
            form.save()   
            return redirect('blog_list')
    else:
        form = BlogForm(instance=blog)

    return render(request, 'create_blog.html', {'form': form})

@login_required
def blog_delete(request, blog_id):
    blog = get_object_or_404(Blogs, id=blog_id, user=request.user)
    if request.method == 'POST':
        blog.delete() 
        return redirect('blog_list')
    return render(request, 'blog_delete.html', {'blog': blog})      

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            login(request, user)
            return redirect('blog_list')  
    else:
        form = UserRegistrationForm()        
    
    return render(request, 'registration/register.html', {'form': form})  


from django.shortcuts import render, get_object_or_404
from .models import Blogs

def blog_detail(request, blog_id):
    blog = get_object_or_404(Blogs, id=blog_id)
    return render(request, "blog_detail.html", {"blog": blog})


def blog_search(request):
    query = request.GET.get('q', '')  # get query string
    results = Blogs.objects.filter(
        Q(content__icontains=query) | Q(user__username__icontains=query)
    ) if query else Blogs.objects.none()

    return render(request, 'blog_search.html', {
        'query': query,
        'results': results
    })