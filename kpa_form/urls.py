from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import KPAFormViewSet

router = DefaultRouter()
router.register(r'kpa-form', KPAFormViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
