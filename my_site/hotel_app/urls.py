from  django.urls import path, include
from .views import *
from rest_framework import routers

router = routers.SimpleRouter()
router.register(r'review', ReviewViewSet, basename='review'),
router.register(r'booking', BookingViewSet, basename='booking'),

urlpatterns = [
    path('', include(router.urls)),
    path('register', RegisterView.as_view(), name='register'),
    path('login', CustomLoginView.as_view(), name='login'),
    path('logout', LogoutView.as_view(), name='logout'),

    path('hotels/', HotelListAPIView.as_view(), name='hotels-list'),
    path('hotels/<int:pk>/', HotelDetailAPIView.as_view(), name='hotels-detail'),
    path('hotels/create/', HotelCreateAPIView.as_view(), name='hotel-create'),
    path('hotels/create/<int:pk>/', HotelEDITAPIView.as_view(), name='hotel-edit'),
    path('rooms/', RoomListAPIView.as_view(), name='room-list'),
    path('rooms/<int:pk>/', RoomDetailAPIView.as_view(), name='room-detail'),
    path('rooms/create/', RoomCreateAPIView.as_view(), name='room-create'),
    path('rooms/create/<int:pk>/', RoomEDITAPIView.as_view(), name='room-edit'),
    path('country/', CountryListAPIView.as_view(), name='country-list'),
    path('country/<int:pk>/', CountryDetailAPIView.as_view(), name='country-detail'),
    path('city/', CityListAPIView.as_view(), name='city-list'),
    path('city/<int:pk>/', CityDetailAPIView.as_view(), name='city-detail'),
    path('user/', UserProfileListAPIView.as_view(), name='user-list'),
    path('user/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user-detail'),
]
