from django.shortcuts import render

LATIN_TO_CYRILLIC = {
    'a': 'а',
    'b': 'б',
    'd': 'д',
    'e': 'е',
    'f': 'ф',
    'g': 'г',
    'h': 'ҳ',
    'i': 'и',
    'j': 'ж',
    'k': 'к',
    'l': 'л',
    'm': 'м',
    'n': 'н',
    'o': 'о',
    'p': 'п',
    'q': 'қ',
    'r': 'р',
    's': 'с',
    't': 'т',
    'u': 'у',
    'v': 'в',
    'x': 'х',
    'y': 'й',
    'z': 'з',
    'sh': 'ш',
    'ch': 'ч',
    'ng': 'нг',
    'ya': 'я',
    'yo': 'ё',
    'yu': 'ю',
    'o‘': 'ў',
    'g‘': 'ғ',
}


def transliterate_name(name):
    name = name.lower()
    for latin, cyrillic in sorted(LATIN_TO_CYRILLIC.items(), key=lambda x: -len(x[0])):
        name = name.replace(latin, cyrillic)
    return name.replace('-', ' ').capitalize()


def basic_invitation(request):
    """
    Render the basic invitation page.
    """
    return render(request, 'basic.html', )


def kelin_basic_invitation(request):
    """
    Render the basic invitation page for the bride's side.
    """
    return render(request, 'kelin_basic.html', )


def invitation(request, name):
    """
    Render the invitation page.
    """
    return render(request, 'special.html', {
        'name': transliterate_name(name),
    })


def kelin_invitation(request, name):
    """
    Render the invitation page for the bride's side.
    """
    return render(request, 'kelin_special.html', {
        'name': transliterate_name(name),
    })
