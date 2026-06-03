from django.shortcuts import render, redirect
from .services.ingest import process_document
from .forms import DocumentForm, QuestionForm
from .services.qa_engine import ask_question
from .models import ChatHistory
from .forms import DocumentForm
from .models import Document


def home(request):

    documents = Document.objects.all().order_by("-uploaded_at")

    return render(
        request,
        "home.html",
        {"documents": documents}
    )

def upload_document(request):

    if request.method == "POST":

        form = DocumentForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            document = form.save()

            process_document(
                document.file.path
            )

            return redirect("home")

    else:

        form = DocumentForm()

    return render(
        request,
        "upload.html",
        {"form": form}
    )

def ask_document(request):

    answer = None
    sources = None

    if request.method == "POST":

        form = QuestionForm(request.POST)

        if form.is_valid():

            question = form.cleaned_data["question"]

            result = ask_question(question)

            answer = result["answer"]

            sources = result["sources"]

            ChatHistory.objects.create(
                question=question,
                answer=answer
            )

    else:

        form = QuestionForm()

    return render(
        request,
        "ask.html",
        {
            "form": form,
            "answer": answer,
            "sources": sources
        }
    )

def history(request):

    chats = ChatHistory.objects.order_by(
        "-created_at"
    )

    return render(
        request,
        "history.html",
        {
            "chats": chats,
            "total_chats": chats.count()
        }
    )