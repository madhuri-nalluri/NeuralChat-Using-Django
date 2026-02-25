from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('chat/<int:conversation_id>/', views.conversation_view, name='conversation'),
    path('api/new-conversation/', views.new_conversation, name='new_conversation'),
    path('api/send-message/', views.send_message, name='send_message'),
    path('api/delete-conversation/<int:conversation_id>/', views.delete_conversation, name='delete_conversation'),
    path('api/conversations/', views.get_conversations, name='get_conversations'),
]
