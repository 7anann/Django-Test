from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("", views.home_view, name="home"),
    path("add-prod/", views.add_product, name="add-product"),
    # path("list-prod/", views.product_list_view, name="product_list_view"),
    path("delete-prod/<int:pk>/", views.delete_product, name="delete_product"),
    path("list-prod/", views.ProductList.as_view()),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
