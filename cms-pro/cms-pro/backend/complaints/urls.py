from rest_framework.routers import DefaultRouter
from .views import ComplaintViewSet, CategoryViewSet

router = DefaultRouter()
router.register("complaints", ComplaintViewSet, basename="complaints")
router.register("categories", CategoryViewSet, basename="categories")

urlpatterns = router.urls
