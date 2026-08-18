from django.contrib import admin
from django.urls import include, path
from movie import views as movie_views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),

    path('', movie_views.home, name='home'),

    path('about/', movie_views.about, name='about'),

    path('news/', include('news.urls')),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)