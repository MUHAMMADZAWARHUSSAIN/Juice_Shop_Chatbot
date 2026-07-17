# from django.contrib import admin
# from django.urls import path
# # from chat.views import ChatbotAPIView, chat_page
# from chat.views import ChatbotAPIView

# urlpatterns = [
#     path("admin/", admin.site.urls),
#     # path("", chat_page, name="chat_page"),
#     path("chat/", ChatbotAPIView.as_view(), name="chatbot")
    
# ]



from django.contrib import admin
from django.urls import path
from chat.views import ChatbotAPIView, ChatSessionMessagesAPIView, ChatUserCreateAPIView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("users/create/", ChatUserCreateAPIView.as_view()),
    path("chat/", ChatbotAPIView.as_view(), name="chatbot"),
    path("chat/session/<int:session_id>/",ChatSessionMessagesAPIView.as_view(),name="chat-session-messages"),
]
