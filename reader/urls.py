from django.urls import path
from .views import home, upload_pdf, upload_success, audiobook_info, read_page
from .views import reset_progress, jump_to_page

urlpatterns = [
    path('', home, name='home'),
    path('upload/', upload_pdf, name='upload_pdf'),
    path('success/', upload_success, name='upload_success'),
    path('info/', audiobook_info, name='audiobook_info'),
    path('read/', read_page, name='read_page'),
    path('reset/', reset_progress, name='reset_progress'),
    path('jump/', jump_to_page, name='jump_to_page'),

]
