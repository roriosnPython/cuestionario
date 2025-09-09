from django.urls import path
from . views import home
from . import views

urlpatterns = [
    path('', home, name='home'),
    path("cuestionario/", views.cuestionario, name="cuestionario"),
    path("gracias/", views.gracias, name="gracias"),
]