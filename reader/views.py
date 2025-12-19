from django.shortcuts import render , redirect
from .forms import AudiobookForm
from .models import Audiobook
from .services.pdf_reader import get_total_pages,extract_page_text
# from .services.tts_engine import speak_text

# Create your views here.


def home(request):
    audiobook = Audiobook.objects.last()
    if audiobook:
        total_pages = get_total_pages(audiobook.pdf.path)
        context = {
            'audiobook': audiobook,
            'total_pages': total_pages
        }
    else:
        context = {}

    return render(request, 'reader/home.html', context)


def upload_pdf(request):
    if request.method == 'POST':
        form = AudiobookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('upload_success')
    else:
        form = AudiobookForm()

    return render(request, 'reader/upload.html', {'form': form})

def upload_success(request):
    return render(request, 'reader/upload_success.html')

def audiobook_info(request):
    audiobook = Audiobook.objects.last()

    if not audiobook:
        return render(request, 'reader/info.html', {'error': 'No audiobook found'})

    total_pages = get_total_pages(audiobook.pdf.path)

    return render(request, 'reader/info.html', {
        'pdf_name': audiobook.pdf.name,
        'total_pages': total_pages,
    })
# def read_page(request):
#     audiobook = Audiobook.objects.last()

#     if not audiobook:
#         return render(request, 'reader/info.html', {'error': 'No audiobook found'})

#     total_pages = get_total_pages(audiobook.pdf.path)

#     # Get pages_to_read from browser input (GET parameter)
#     pages_to_read = int(request.GET.get('pages', 1))

#     # Limit reading so it does not exceed remaining pages
#     pages_remaining = total_pages - audiobook.current_page
#     pages_to_read = min(pages_to_read, pages_remaining)

#     for _ in range(pages_to_read):
#         text = extract_page_text(audiobook.pdf.path, audiobook.current_page)
#         if text:
#             # Speak only first 1000 characters to avoid long blocking
#             speak_text(text[:1000])
#         audiobook.current_page += 1
#         audiobook.save()

#     return render(request, 'reader/read.html', {
#         'current_page': audiobook.current_page,
#         'total_pages': total_pages,
#         'pages_read': pages_to_read
#     })


from django.conf import settings
from .services.audio_generator import generate_audio_for_page


def read_page(request):
    audiobook = Audiobook.objects.last()

    if not audiobook:
        return render(request, 'reader/info.html', {'error': 'No audiobook found'})

    total_pages = get_total_pages(audiobook.pdf.path)

    if audiobook.current_page >= total_pages:
        return render(request, 'reader/info.html', {'error': 'Audiobook finished'})

    # Try next readable page (max 5 attempts)
    attempts = 0
    text = None

    while attempts < 5 and audiobook.current_page < total_pages:
        text = extract_page_text(audiobook.pdf.path, audiobook.current_page)
        if text and text.strip():
            break
        audiobook.current_page += 1
        attempts += 1

    if not text or not text.strip():
        return render(request, 'reader/info.html', {
            'error': 'No readable text found in nearby pages'
        })

    page_number = audiobook.current_page + 1
    audio_path = generate_audio_for_page(text[:500], page_number)

    audiobook.current_page += 1
    audiobook.save()

    audio_url = audio_path.replace(
        str(settings.MEDIA_ROOT),
        settings.MEDIA_URL
    )

    return render(request, 'reader/read.html', {
        'audio_file': audio_url,
        'current_page': audiobook.current_page,
        'total_pages': total_pages
    })

from django.shortcuts import get_object_or_404

def reset_progress(request):
    audiobook = Audiobook.objects.last()
    if audiobook:
        audiobook.current_page = 0
        audiobook.save()
    return redirect('home')


def jump_to_page(request):
    audiobook = Audiobook.objects.last()
    if audiobook and request.method == 'POST':
        try:
            page = int(request.POST.get('page_number', 1)) - 1  # zero-based index
            total_pages = get_total_pages(audiobook.pdf.path)
            if 0 <= page < total_pages:
                audiobook.current_page = page
                audiobook.save()
        except ValueError:
            pass
    return redirect('home')
