from django.contrib import admin
from django.urls import path,include
from django.conf.urls.static import static
from django.conf import settings


# urlpatterns = [
#     path('admin/',admin.site.urls),
#     path('',include('sellerapp.urls')),
#     path('userapp/',include('userapp.urls')),


urlpatterns = [
    path('admin/', admin.site.urls),
    path('userapp/', include('userapp.urls')),  # Ensure userapp is correctly prefixed
    path('', include('sellerapp.urls')),  # Seller app routes



   
    ]
if settings.DEBUG:
    # urlpatterns += static(settings.STATIC_URL)
     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

    



