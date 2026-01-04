from django.shortcuts import render

# Create your views here.


def home(request):
    stats = None
    text = ''
    if request.method == "POST":
        text = request.POST.get('text', '')
        if text:
            total_words = len(text)

            word_split = text.split()
            word_count = len(word_split)

            time_readbilyty = word_count / 3


            longest_word = max(word_split, key=len) if word_split else "Loser, HAHAAHAHAH"
            shortest_word = min(word_split, key=len) if word_split else "ARE YOU SURE?"
        stats = {
            "total_words": total_words,
            "word_count": word_count,
            "time_readbilyty": round(time_readbilyty, 1),
            "longest_word": longest_word,
            "shortest_word": shortest_word
        }
    context = {"text": text, "stats": stats}
    return render(request, "counter/home.html", context)