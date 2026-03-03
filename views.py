from django.shortcuts import render

videos = [
    {
        "titulo": "Resident Evil Requiem - Tutorial Gameplay",
        "descripcion": "Aprende a sobrevivir y dominar el juego Resident Evil Requiem.",
        "url_video": "https://www.youtube.com/embed/LXb3EKWsInQ",
        "imagen": "https://i.imgur.com/abcdef1.jpg"
    },
    {
        "titulo": "Fortnite - Construcción Rápida",
        "descripcion": "Aprende a construir rápido y ganar partidas en Fortnite.",
        "url_video": "https://www.youtube.com/embed/2gUtfBmw86Y",
        "imagen": "https://i.imgur.com/1bX5QH6.jpg"
    },
    {
        "titulo": "Minecraft - Trampas y Mecanismos",
        "descripcion": "Tutorial completo para hacer trampas y mecanismos.",
        "url_video": "https://www.youtube.com/embed/KX3E6jdM3X0",
        "imagen": "https://i.imgur.com/4Y5aFh7.jpg"
    },
    {
        "titulo": "Genshin Impact - Guía de Comienzo",
        "descripcion": "Todo lo que necesitas saber para empezar en Genshin Impact.",
        "url_video": "https://www.youtube.com/embed/abcd1234",
        "imagen": "https://i.imgur.com/2Y5Qh3k.jpg"
    },
]

def inicio(request):
    return render(request, "inicio.html", {"videos": videos})
