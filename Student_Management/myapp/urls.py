from rest_framework.routers import DefaultRouter


from myapp.views import student_viewset,ContactViewSet

router=DefaultRouter()
router.register('student',student_viewset)
router.register('contacts', ContactViewSet)
urlpatterns=router.urls

