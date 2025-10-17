from django.urls import path
from . import views

urlpatterns = [
    #    path('', views.downloader_home, name='downloader_home'),
    #     path('get_video_info/', views.get_video_info, name='get_video_info'),
    #     path('download_video/', views.download_video, name='download_video'),
    path('', views.home, name='youtube_downloader_home'),
       path('get_video_info/', views.get_video_info, name='get_video_info'),
    path('download_video/', views.download_video, name='download_video'),
]