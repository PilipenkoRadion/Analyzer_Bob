from django.shortcuts import render
from .forms import TexAnalyzer
# Create your views here.


def home(request):
    stats = None
    text = ''
    form = TexAnalyzer()
    if request.method == "POST":
        form = TexAnalyzer(request.POST)
        if form.is_valid():
            text = form.cleaned_data["text"]
            total_words = len(text)

            word_split = text.split()
            word_count = len(word_split)

            time_readbilyty = word_count / 3


            longest_word = max(word_split, key=len) if word_split else "Loser, HAHAAHAHAH"
            shortest_word = min(word_split, key=len) if word_split else "ARE YOU SURE?"

            questions = text.count("?")
            exclamation_mark = text.count("!")
            punkt = text.count(".")
            

            big_letter = sum(1 for i in text if i.isupper()) # ПОМЕТОЧКА issuper большые буквы islower маленькие isdigit цифры
            small_letter = sum(1 for i in text if i.islower())

            numbers = sum(1 for i in text if i.isdigit())




            stats = {
                "total_words": total_words,
                "word_count": word_count,
                "time_readbilyty": round(time_readbilyty, 1),
                "longest_word": longest_word,
                "shortest_word": shortest_word,
                "questions": questions,
                "explamination_mark": exclamation_mark,
                "punkt": punkt,
                "small_letter": small_letter,
                "big_letter": big_letter,
                "numbers": numbers,
            }
    context = {"text": text, "stats": stats, "form": form}
    return render(request, "counter/home.html", context)