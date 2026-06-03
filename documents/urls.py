from django.urls import path
from . import views

urlpatterns = [

    path(
        "",
        views.home,
        name="home"
    ),

    path(
        "upload/",
        views.upload_document,
        name="upload_document"
    ),

    path(
        "ask/",
        views.ask_document,
        name="ask_document"
    ),

    path(
         "history/",
         views.history,
         name="history"
    ),
]