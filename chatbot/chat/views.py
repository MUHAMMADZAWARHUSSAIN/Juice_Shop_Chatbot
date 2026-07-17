from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import ChatMessage
from .serializers import ChatMessageSerializer
from .services import get_ai_reply


# def chat_page(request):
#     chats = ChatMessage.objects.all().order_by("-created_at")
#     return render(request, "chat/index.html", {"chats": chats})



# class ChatbotAPIView(APIView):
#     def post(self, request):
#         user_message = request.data.get("message")

#         if not user_message:
#             return Response(
#                 {"error": "Message is required"},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         bot_reply = get_ai_reply(user_message)

#         chat = ChatMessage.objects.create(
#             user_message=user_message,
#             bot_reply=bot_reply
#         )

#         serializer = ChatMessageSerializer(chat)
#         return Response(serializer.data, status=status.HTTP_201_CREATED)





# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status
# from .models import ChatMessage
# from .serializers import ChatMessageSerializer
# from .services import get_ai_reply


# class ChatbotAPIView(APIView):
#     """
#     ✅ GET  → Chat history
#     ✅ POST → Send message to AI & save
#     """

#     def get(self, request):
#         chats = ChatMessage.objects.all().order_by("-created_at")
#         serializer = ChatMessageSerializer(chats, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)

#     def post(self, request):
#         # ✅ Body OR Query param dono se message lo
#         message = (
#             request.data.get("user_message")
#             or request.data.get("message")
#             or request.query_params.get("user_message")
#             or request.query_params.get("message")
#         )

#         if not message:
#             return Response(
#                 {"error": "Message is required"},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         try:
#             bot_reply = get_ai_reply(message)
#         except Exception as e:
#             return Response(
#                 {"error": f"AI reply failed: {str(e)}"},
#                 status=status.HTTP_500_INTERNAL_SERVER_ERROR
#             )

#         chat = ChatMessage.objects.create(
#             user_message=message,
#             bot_reply=bot_reply
#         )

#         serializer = ChatMessageSerializer(chat)
#         return Response(serializer.data, status=status.HTTP_201_CREATED)












from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import ChatSession, ChatMessage
from .serializers import ChatMessageSerializer
from .services import get_ai_reply


class ChatbotAPIView(APIView):
    """
    POST:
    - Create chat session (if not exists)
    - Send message to bot
    - Prevent duplicate questions in same session
    """

    def post(self, request):
        username = request.data.get("username")
        message = request.data.get("message")
        session_id = request.data.get("session_id")

        # 🔹 Validation
        if not username or not message:
            return Response(
                {"error": "username and message are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 🔹 Get or create session
        if session_id:
            try:
                session = ChatSession.objects.get(id=session_id)
            except ChatSession.DoesNotExist:
                return Response(
                    {"error": "Invalid session_id"},
                    status=status.HTTP_400_BAD_REQUEST
                )
        else:
            session = ChatSession.objects.create(
                username=username,
                session_title=f"{username}'s Chat"
            )

        # 🔥 Repeat question check (SAME SESSION)
        already_asked = ChatMessage.objects.filter(
            session=session,
            user_message__iexact=message.strip()
        ).exists()

        if already_asked:
            return Response({
                "session_id": session.id,
                "username": username,
                "user_message": message,
                "bot_reply": (
                    "🙂 You’ve already asked this question before. "
                    "Please feel free to ask a different question."
                )
            }, status=status.HTTP_200_OK)

        # 🔹 AI reply
        bot_reply = get_ai_reply(message, session)

        # 🔹 Save chat
        ChatMessage.objects.create(
            session=session,
            user_message=message,
            bot_reply=bot_reply
        )

        return Response({
            "session_id": session.id,
            "username": username,
            "user_message": message,
            "bot_reply": bot_reply
        }, status=status.HTTP_201_CREATED)


class ChatSessionMessagesAPIView(APIView):
    """
    GET:
    - Get all messages of a specific session using session_id
    """

    def get(self, request, session_id):
        try:
            session = ChatSession.objects.get(id=session_id)
        except ChatSession.DoesNotExist:
            return Response(
                {"error": "Session not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        messages = ChatMessage.objects.filter(
            session=session
        ).order_by("created_at")

        serializer = ChatMessageSerializer(messages, many=True)

        return Response({
            "session_id": session.id,
            "username": session.username,
            "messages": serializer.data
        }, status=status.HTTP_200_OK)





from .models import ChatUser

class ChatUserCreateAPIView(APIView):

    def post(self, request):
        username = request.data.get("username")

        if not username:
            return Response(
                {"error": "username is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if ChatUser.objects.filter(username=username).exists():
            return Response(
                {"error": "User already exists"},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = ChatUser.objects.create(username=username)

        return Response({
            "id": user.id,
            "username": user.username,
            "message": "User created successfully"
        }, status=status.HTTP_201_CREATED)
