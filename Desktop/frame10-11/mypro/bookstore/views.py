from django.http import HttpResponse

TOP_BOOKS = [
    None, 
    {"title": "Книга перша", "author": "Автор 1", "rating": 5.0}, 
    {"title": "Книга друга", "author": "Автор 2", "rating": 4.8}, #Chat GPT
    {"title": "Книга третя", "author": "Автор 3", "rating": 4.5}, 
    {"title": "Книга четверта", "author": "Автор 4", "rating": 4.2}, 
]


def home(request):
    return HttpResponse("<h1>Main Page</h1>")

def writers(request):
    return HttpResponse(f"<h1>Інформація про письменника</h1>")

def writers_name(request, name):
    return HttpResponse(f"<h1>Інформація про письменника: {name.capitalize()}</h1>")

def bestbook(request):
    return HttpResponse("<h1>Bestbook Page</h1>")

def book_detail(request, book_id):
    book = TOP_BOOKS[book_id]
    
    html_response = f"""
    <h1>Інформація про книгу №{book_id}</h1>
    <h2>{book['title']}</h2>
    <p><b>Автор:</b> {book['author']}</p>
    <p><b>Рейтинг:</b> {book['rating']}</p>
    """
    
    return HttpResponse(html_response)



def writers_year(request, name ,year):
    return HttpResponse(f"This is year - {year} of writer {name}")

def cities(request, name ,year):
    return HttpResponse(f"This is year - {year} of town {name}")














