import json
import anthropic
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, StreamingHttpResponse
from django.views.decorators.http import require_POST
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.conf import settings
from .models import Conversation, Message


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'chat/register.html', {'form': form})


@login_required
def home(request):
    conversations = Conversation.objects.filter(user=request.user)
    return render(request, 'chat/home.html', {'conversations': conversations})


@login_required
def conversation_view(request, conversation_id):
    conversation = get_object_or_404(Conversation, id=conversation_id, user=request.user)
    conversations = Conversation.objects.filter(user=request.user)
    messages = conversation.messages.all()
    return render(request, 'chat/home.html', {
        'conversations': conversations,
        'active_conversation': conversation,
        'messages': messages,
    })


@login_required
@require_POST
def new_conversation(request):
    conversation = Conversation.objects.create(user=request.user)
    return JsonResponse({'id': conversation.id, 'title': conversation.title})


@login_required
@require_POST
def send_message(request):
    data = json.loads(request.body)
    conversation_id = data.get('conversation_id')
    user_message = data.get('message', '').strip()

    if not user_message:
        return JsonResponse({'error': 'Message cannot be empty'}, status=400)

    # Get or create conversation
    if conversation_id:
        conversation = get_object_or_404(Conversation, id=conversation_id, user=request.user)
    else:
        conversation = Conversation.objects.create(user=request.user)

    # Save user message
    Message.objects.create(
        conversation=conversation,
        role='user',
        content=user_message
    )

    # Update title if first message
    if conversation.messages.count() == 1:
        title = user_message[:50] + ('...' if len(user_message) > 50 else '')
        conversation.title = title
        conversation.save()

    # Get conversation history
    history = [
        {'role': msg.role, 'content': msg.content}
        for msg in conversation.messages.all()
    ]

    # Call Anthropic API
    try:
        client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY)
        response = client.messages.create(
            model='claude-opus-4-6',
            max_tokens=2048,
            system="You are a helpful, harmless, and honest AI assistant.",
            messages=history
        )
        assistant_reply = response.content[0].text
    except Exception as e:
        assistant_reply = f"Sorry, I encountered an error: {str(e)}"

    # Save assistant message
    Message.objects.create(
        conversation=conversation,
        role='assistant',
        content=assistant_reply
    )

    return JsonResponse({
        'conversation_id': conversation.id,
        'conversation_title': conversation.title,
        'reply': assistant_reply,
    })


@login_required
@require_POST
def delete_conversation(request, conversation_id):
    conversation = get_object_or_404(Conversation, id=conversation_id, user=request.user)
    conversation.delete()
    return JsonResponse({'success': True})


@login_required
def get_conversations(request):
    conversations = Conversation.objects.filter(user=request.user).values('id', 'title', 'updated_at')
    return JsonResponse({'conversations': list(conversations)})
