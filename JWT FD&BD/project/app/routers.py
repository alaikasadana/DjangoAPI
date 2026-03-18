from app.views import EmployeeViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'employees',  EmployeeViewSet, basename='user')
urlpatterns = router.urls