from django.shortcuts import render, redirect, get_object_or_404
from .models import Game, Favorite
from django.contrib.auth.decorators import login_required
from .forms import GameFilterForm


def home(request):
    # Форма поиска и фильтрации
    form = GameFilterForm(request.GET or None)

    games = Game.objects.all()

    # Применяем фильтры из формы
    if form.is_valid():
        search = form.cleaned_data.get('search')
        genre = form.cleaned_data.get('genre')

        if search:
            games = games.filter(title__icontains=search)
        if genre:
            games = games.filter(genre=genre)

    # Избранное текущего пользователя
    user_favorites = []
    if request.user.is_authenticated:
        user_favorites = [fav.game.id for fav in Favorite.objects.filter(user=request.user)]

    return render(request, 'games/home.html', {
        'games': games,
        'form': form,
        'user_favorites': user_favorites
    })


@login_required
def toggle_favorite(request, game_id):
    # Получаем игру по id или 404
    game = get_object_or_404(Game, id=game_id)

    # Проверяем, есть ли уже избранное
    favorite, created = Favorite.objects.get_or_create(user=request.user, game=game)
    if not created:
        favorite.delete()  # если уже было — удаляем

    # Перенаправляем на главную
    return redirect('home')
