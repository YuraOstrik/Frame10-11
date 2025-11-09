from django.urls import path, re_path
from . import views

urlpatterns = [
    path("", views.home),
    path("writers/", views.writers), 
    path("writers/<str:name>/", views.writers_name), 
    path("bestbook", views.bestbook),
    path("bestbook/<int:book_id>/", views.book_detail),

    path("writers/<str:name>/<int:year>/", views.writers_year), 
    path("cities/<str:name>/<int:year>/", views.cities),
]













