from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PollViewSet, VoteViewSet
from rest_framework.authtoken.views import obtain_auth_token


router = DefaultRouter()
router.register(r'polls', PollViewSet, basename='poll')
router.register(r'votes', VoteViewSet, basename='Vote')
  

urlpatterns = [
    path('', include(router.urls)),
    path('login/', obtain_auth_token, name='login'), 
    
]


