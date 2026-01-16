from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Feedbacks
from .serializer import FeedbackSerializer
from django.shortcuts import get_object_or_404
from User.models import Users

@api_view(['GET', 'POST'])
def feedback_list(request):
    if request.method == 'POST':
        serializer = FeedbackSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    feedbacks = Feedbacks.objects.all()
    # Filtering logic
    user = request.GET.get('user')
    business = request.GET.get('business')
    sentiment = request.GET.get('sentiment')
    is_spam = request.GET.get('is_spam')
    is_blocked = request.GET.get('is_blocked')
    created_after = request.GET.get('created_after')
    created_before = request.GET.get('created_before')
    min_rating = request.GET.get('min_rating')
    max_rating = request.GET.get('max_rating')
    comment = request.GET.get('comment')

    if user:
        feedbacks = feedbacks.filter(user__id=user)
    if business:
        feedbacks = feedbacks.filter(business__id=business)
    if sentiment:
        feedbacks = feedbacks.filter(sentiment=sentiment)
    if is_spam is not None:
        if is_spam.lower() == 'true':
            feedbacks = feedbacks.filter(is_spam=True)
        elif is_spam.lower() == 'false':
            feedbacks = feedbacks.filter(is_spam=False)
    if is_blocked is not None:
        if is_blocked.lower() == 'true':
            feedbacks = feedbacks.filter(is_blocked=True)
        elif is_blocked.lower() == 'false':
            feedbacks = feedbacks.filter(is_blocked=False)
    if created_after:
        feedbacks = feedbacks.filter(created_at__gte=created_after)
    if created_before:
        feedbacks = feedbacks.filter(created_at__lte=created_before)
    if min_rating:
        feedbacks = feedbacks.filter(rating__gte=min_rating)
    if max_rating:
        feedbacks = feedbacks.filter(rating__lte=max_rating)
    if comment:
        feedbacks = feedbacks.filter(comment__icontains=comment)

    serializer = FeedbackSerializer(feedbacks, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def user_feedbacks(request, user_id):
    """
    Get all feedbacks given by a specific user to all businesses, with filtering support
    """
    user = get_object_or_404(Users, pk=user_id)
    feedbacks = Feedbacks.objects.filter(user=user)
    # Filtering logic (same as above, except user is already filtered)
    business = request.GET.get('business')
    sentiment = request.GET.get('sentiment')
    is_spam = request.GET.get('is_spam')
    is_blocked = request.GET.get('is_blocked')
    created_after = request.GET.get('created_after')
    created_before = request.GET.get('created_before')
    min_rating = request.GET.get('min_rating')
    max_rating = request.GET.get('max_rating')
    comment = request.GET.get('comment')

    if business:
        feedbacks = feedbacks.filter(business__id=business)
    if sentiment:
        feedbacks = feedbacks.filter(sentiment=sentiment)
    if is_spam is not None:
        if is_spam.lower() == 'true':
            feedbacks = feedbacks.filter(is_spam=True)
        elif is_spam.lower() == 'false':
            feedbacks = feedbacks.filter(is_spam=False)
    if is_blocked is not None:
        if is_blocked.lower() == 'true':
            feedbacks = feedbacks.filter(is_blocked=True)
        elif is_blocked.lower() == 'false':
            feedbacks = feedbacks.filter(is_blocked=False)
    if created_after:
        feedbacks = feedbacks.filter(created_at__gte=created_after)
    if created_before:
        feedbacks = feedbacks.filter(created_at__lte=created_before)
    if min_rating:
        feedbacks = feedbacks.filter(rating__gte=min_rating)
    if max_rating:
        feedbacks = feedbacks.filter(rating__lte=max_rating)
    if comment:
        feedbacks = feedbacks.filter(comment__icontains=comment)

    serializer = FeedbackSerializer(feedbacks, many=True)
    return Response(serializer.data)

@api_view(['GET', 'PUT', 'PATCH', 'DELETE', 'POST'])
def feedback_detail(request, pk):
    feedback = get_object_or_404(Feedbacks, pk=pk)

    if request.method == 'GET':
        serializer = FeedbackSerializer(feedback)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = FeedbackSerializer(feedback, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

    elif request.method == 'PATCH':
        serializer = FeedbackSerializer(feedback, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        feedback.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    elif request.method == 'POST':
        serializer = FeedbackSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)
    
    
    
