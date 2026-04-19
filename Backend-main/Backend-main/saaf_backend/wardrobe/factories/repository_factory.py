# wardrobe/factories/repository_factory.py

from django.conf import settings

from wardrobe.repositories.postgres.postgres_basket_repository import PostgresBasketRepository
from wardrobe.repositories.postgres.postgres_calendar_repository import PostgresCalendarRepository
from wardrobe.repositories.postgres.postgres_cloth_repository import PostgresClothRepository
from wardrobe.repositories.postgres.postgres_collection_repository import PostgresCollectionRepository
from wardrobe.repositories.postgres.postgres_favorite_repository import PostgresFavoriteRepository
from wardrobe.repositories.postgres.postgres_feed_repository import PostgresFeedRepository
from wardrobe.repositories.postgres.postgres_feedback_repository import PostgresFeedbackRepository
from wardrobe.repositories.postgres.postgres_itinerary_repository import PostgresItineraryRepository
from wardrobe.repositories.postgres.postgres_order_repository import PostgresOrderRepository
from wardrobe.repositories.postgres.postgres_outfit_repository import PostgresOutfitRepository
from wardrobe.repositories.postgres.postgres_packing_repository import PostgresPackingRepository
from wardrobe.repositories.postgres.postgres_recommendation_repository import PostgresRecommendationRepository
from wardrobe.repositories.postgres.postgres_social_repository import PostgresSocialRepository
from wardrobe.repositories.postgres.postgres_suitcase_repository import PostgresSuitcaseRepository
from wardrobe.repositories.postgres.postgres_trip_repository import PostgresTripRepository
from wardrobe.repositories.postgres.postgres_user_repository import PostgresUserRepository
from wardrobe.repositories.postgres.postgres_weather_cache_repository import PostgresWeatherCacheRepository
from wardrobe.repositories.postgres.postgres_weather_repository import PostgresWeatherForecastRepository

from wardrobe.repositories.mysql.mysql_basket_repository import MySqlBasketRepository
from wardrobe.repositories.mysql.mysql_calendar_repository import MySqlCalendarRepository
from wardrobe.repositories.mysql.mysql_cloth_repository import MySqlClothRepository
from wardrobe.repositories.mysql.mysql_collection_repository import MySqlCollectionRepository
from wardrobe.repositories.mysql.mysql_favorite_repository import MySqlFavoriteRepository
from wardrobe.repositories.mysql.mysql_feed_repository import MySqlFeedRepository
from wardrobe.repositories.mysql.mysql_feedback_repository import MySqlFeedbackRepository
from wardrobe.repositories.mysql.mysql_itinerary_repository import MySqlItineraryRepository
from wardrobe.repositories.mysql.mysql_order_repository import MySqlOrderRepository
from wardrobe.repositories.mysql.mysql_outfit_repository import MySqlOutfitRepository
from wardrobe.repositories.mysql.mysql_packing_repository import MySqlPackingRepository
from wardrobe.repositories.mysql.mysql_recommendation_repository import MySqlRecommendationRepository
from wardrobe.repositories.mysql.mysql_social_repository import MySqlSocialRepository
from wardrobe.repositories.mysql.mysql_suitcase_repository import MySqlSuitcaseRepository
from wardrobe.repositories.mysql.mysql_trip_repository import MySqlTripRepository
from wardrobe.repositories.mysql.mysql_user_repository import MySqlUserRepository
from wardrobe.repositories.mysql.mysql_weather_cache_repository import MySqlWeatherCacheRepository
from wardrobe.repositories.mysql.mysql_weather_repository import MySqlWeatherForecastRepository
    

class RepositoryFactory:

    @staticmethod
    def get_basket_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlBasketRepository()
        return PostgresBasketRepository()
    
    @staticmethod
    def get_calendar_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlCalendarRepository()
        return PostgresCalendarRepository()
    
    @staticmethod
    def get_cloth_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlClothRepository()
        return PostgresClothRepository()
    
    @staticmethod
    def get_collection_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlCollectionRepository()
        return PostgresCollectionRepository()
    
    @staticmethod
    def get_favorite_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlFavoriteRepository()
        return PostgresFavoriteRepository()
    
    @staticmethod
    def get_feed_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlFeedRepository()
        return PostgresFeedRepository()
    
    @staticmethod
    def get_feedback_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlFeedbackRepository()
        return PostgresFeedbackRepository()
    
    @staticmethod
    def get_itinerary_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlItineraryRepository()
        return PostgresItineraryRepository()

    @staticmethod
    def get_order_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlOrderRepository()
        return PostgresOrderRepository()
    
    @staticmethod
    def get_outfit_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlOutfitRepository()
        return PostgresOutfitRepository()
    
    @staticmethod
    def get_packing_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlPackingRepository()
        return PostgresPackingRepository()
    
    @staticmethod
    def get_recommendation_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlRecommendationRepository()
        return PostgresRecommendationRepository()

    @staticmethod
    def get_social_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlSocialRepository()
        return PostgresSocialRepository()

    @staticmethod
    def get_suitcase_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlSuitcaseRepository()
        return PostgresSuitcaseRepository()
    
    @staticmethod
    def get_trip_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlTripRepository()
        return PostgresTripRepository()

    @staticmethod
    def get_user_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlUserRepository()
        return PostgresUserRepository()
    
    @staticmethod
    def get_weather_cache_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlWeatherCacheRepository()
        return PostgresWeatherCacheRepository()
    
    @staticmethod
    def get_weather_repository():
        if settings.DB_TYPE == "mysql":
            return MySqlWeatherForecastRepository()
        return PostgresWeatherForecastRepository()
    


    

    
    
   

    

    