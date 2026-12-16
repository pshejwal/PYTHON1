from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .models import Book
from .forms import BookForm


# Display all books


def book_list(request):
    books = Book.objects.all()

    search_query = request.GET.get('search')

    if search_query:
        books = books.filter(
            bookname__icontains=search_query
        ) | books.filter(
            author__icontains=search_query
        )

    total_books = Book.objects.count()

    return render(request, 'books/book_list.html', {
        'books': books,
        'total_books': total_books,
        'search_query': search_query
    })



# Add new book
def book_add(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book added successfully!')
            return redirect('book_list')
    else:
        form = BookForm()

    return render(request, 'books/book_form.html', {'form': form})


# Edit existing book

def book_edit(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            messages.success(request, 'Book updated successfully!')
            return redirect('book_list')
    else:
        form = BookForm(instance=book)

    return render(request, 'books/book_form.html', {'form': form})



# Delete book

def book_delete(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.delete()
        messages.success(request, 'Book deleted successfully!')
        return redirect('book_list')

    return render(request, 'books/book_confirm_delete.html',
                  {'book': book})
