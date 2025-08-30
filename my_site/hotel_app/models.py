from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from django.core.validators import MinValueValidator, MaxValueValidator


class Country(models.Model):
    country_name = models.CharField(max_length=32, unique=True)
    country_image = models.ImageField(upload_to='country_image/')

    def __str__(self):
        return f'{self.country_name}'


class UserProfile(AbstractUser):
    ROLE_CHOICES = (
        ('simpleUser', 'simpleUser'),
        ('ownerUser', 'ownerUser')
    )
    country = models.ForeignKey(Country, on_delete=models.CASCADE, null=True, blank=True)
    user_role = models.CharField(max_length=16, choices=ROLE_CHOICES, default='simpleUser')
    phone_number = PhoneNumberField(region='KG', null=True, blank=True)
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(18),
                                                       MaxValueValidator(70)],
                                           null=True, blank=True),

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'


class City(models.Model):
    city_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return f'{self.city_name}'


class Hotel(models.Model):
    hotel_name = models.CharField(max_length=32)
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel_descriptions = models.TextField()
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='hotels')
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='hotel_city')
    address = models.CharField(max_length=64)
    hotel_stars = models.PositiveSmallIntegerField(validators=[MinValueValidator(1),
                                                               MaxValueValidator(5)])
    hotel_video = models.FileField(upload_to='hotel_video/', null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.hotel_name}, {self.country}-{self.city}'

    def get_avg_rating(self):
        rating = self.reviews.all()
        if rating.exists():
            return round(sum([i.stars for i in rating]) / rating.count(), 2)
        return 0

    def get_count_people(self):
        return self.reviews.count()


class HotelImage(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='hotel_images')
    hotel_image = models.ImageField(upload_to='hotel_images/', null=True, blank=True)


class Room(models.Model):
    room_number = models.PositiveSmallIntegerField()
    hotel_room = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='rooms')
    TYPE_ROOM = (
        ('люкс', 'люкс'),
        ('семейный', 'семейный'),
        ('одноместный', 'одноместный'),
        ('двухместный', 'двухместный')
    )
    room_type = models.CharField(max_length=16, choices=TYPE_ROOM)
    STATUS_CHOICES = (
        ('свободен', 'свободен'),
        ('забронирован', 'забронирован'),
        ('занят', 'занят')
    )
    room_status = models.CharField(max_length=16, choices=STATUS_CHOICES)
    room_price = models.PositiveSmallIntegerField()
    all_includest = models.BooleanField(default=False)
    room_descriptions = models.TextField()

    def __str__(self):
        return f'{self.hotel_room}-{self.room_number}-{self.room_type}'


class RoomImage(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='room_images')
    room_image = models.ImageField(upload_to='room_images/', null=True, blank=True)


class Review(models.Model):
    user_name = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='reviews')
    text = models.TextField()
    stars = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 11)], null=True, blank=True)

    def __str__(self):
        return f'{self.user_name}-{self.hotel}-{self.stars}'


class Booking(models.Model):
    hotel_book = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room_book = models.ForeignKey(Room, on_delete=models.CASCADE)
    user_book = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    check_in = models.DateTimeField()
    check_out = models.DateTimeField()
    total_price = models.PositiveSmallIntegerField(default=0)
    STATUS_BOOK_CHOICES = (
        ('отменено', 'отменено'),
        ('подверждено', 'подверждено')
    )
    status_book = models.CharField(max_length=15, choices=STATUS_BOOK_CHOICES)

    def __str__(self):
        return f'{self.user_book}-{self.hotel_book}-{self.room_book}-{self.status_book}'
