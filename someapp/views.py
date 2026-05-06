from django.views.generic import ListView, FormView
from django.urls import reverse
from .models import Book
from .forms import BookForm

class BookListView(ListView):
    model = Book
    template_name = 'book_list.html'
    context_object_name = 'books'

class BookCreateView(FormView):
    template_name = 'book_create.html'
    form_class = BookForm
    success_url = '/books/'
    
    def form_valid(self, form):
        Book.objects.create(
            title=form.cleaned_data['title'],
            author=form.cleaned_data['author']
        )
        return super().form_valid(form)
    
    def form_invalid(self, form):
        return self.render_to_response(self.get_context_data(form=form))