from django.urls import path
from .views import home, template_demo, index, post_detail

urlpatterns = [
    path('', index, name='index'),
    path('post/<int:post_id>/<slug:post_slug>/', post_detail, name='post_detail'),
    path('home/', home, name='home'),
    path('demo/', template_demo, name='template_demo'),
]