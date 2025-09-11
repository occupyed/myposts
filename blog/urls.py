from django.urls import path
from .views import post_list, post_detail, add_comment

urlpatterns = [
    path('', post_list, name='post_list'),
    path('post/<slug:post_slug>/', post_detail, name='post_detail'),
    path('post/<slug:post_slug>/add-comment/', add_comment, name='add_comment'),
]