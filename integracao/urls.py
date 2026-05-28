from django.urls import path
from .views import PrecoTapetesView

urlpatterns = [
    # definindo rota 'precos/' associada à view
    path('precos/', PrecoTapetesView.as_view(), name='preco-tapetes'),
]