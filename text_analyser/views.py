from django.shortcuts import render

def index(request):


    results = None


    if request.method == 'POST':
        text = request.POST.get('user_text', '')
        word_count = text.split()

    if word_count:
        longest_word = max(word_count, key=len)
    else :
        longest_word = ''


    results = {
        'char_count': len(text),
        'word_count': len(word_count),
        'longest_word': longest_word
    }        


        
