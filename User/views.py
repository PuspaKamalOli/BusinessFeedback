from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Users
from .serializer import UserSerializer
from django.shortcuts import get_object_or_404
from Feedback.models import Feedbacks
from Feedback.serializer import FeedbackSerializer
from django.db.models import Count, Q, Avg, Max
from django.utils import timezone as django_timezone
from datetime import datetime, time

@api_view(['GET', 'POST'])
def user_list(request):
    if request.method == 'POST':
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    users = Users.objects.all()
    # Filtering logic
    username = request.GET.get('username')
    email = request.GET.get('email')
    is_active = request.GET.get('is_active')
    date_joined_after = request.GET.get('date_joined_after')
    date_joined_before = request.GET.get('date_joined_before')

    address = request.GET.get('address')
    if username:
        users = users.filter(username__icontains=username)
    if email:
        users = users.filter(email__icontains=email)
    if is_active is not None:
        if is_active.lower() == 'true':
            users = users.filter(is_active=True)
        elif is_active.lower() == 'false':
            users = users.filter(is_active=False)
    if date_joined_after:
        users = users.filter(date_joined__gte=date_joined_after)
    if date_joined_before:
        users = users.filter(date_joined__lte=date_joined_before)
        
    if address:
        users = users.filter(address__icontains=address)

    serializer = UserSerializer(users, many=True)
    return Response(serializer.data)
      

@api_view(['GET', 'PUT', 'DELETE', 'POST', 'PATCH'])
def user_detail(request, pk):
    user=get_object_or_404(Users, pk=pk)
    
    if request.method == 'GET':
        serializer = UserSerializer(user)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = UserSerializer(user, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    elif request.method == 'POST':
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'PATCH':
        serializer = UserSerializer(user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)

@api_view(['GET'])
def user_feedbacks(request, pk):
    user = get_object_or_404(Users, pk=pk)
    feedbacks = Feedbacks.objects.filter(user=user)
    # Filtering logic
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

@api_view(['GET'])
def user_rankings(request):
    """
    Get users ranked by the number of non-offensive feedbacks they've given.
    Supports filtering by date range and minimum feedback count.
    """
    # Get query parameters for filtering
    min_feedbacks = request.GET.get('min_feedbacks', 1)
    date_after = request.GET.get('date_after')
    date_before = request.GET.get('date_before')
    profession = request.GET.get('profession')
    address = request.GET.get('address')
    order_by = request.GET.get('order_by', 'score')  # score|useful|total|recency
    order_dir = request.GET.get('order_dir', 'desc')  # asc|desc
    limit = request.GET.get('limit', 10)  # Default to top 10
    
    # Start with all users
    users = Users.objects.all()
    if profession:
        users = users.filter(profession__icontains=profession)
    if address:
        users = users.filter(address__icontains=address)
    
    # Filter feedbacks by non-spam and useful content
    useful_feedbacks = Feedbacks.objects.filter(is_spam=False, is_useful=True)
    base_feedbacks = Feedbacks.objects.filter(is_spam=False)

    # Robust date parsing (accept YYYY-MM-DD or ISO datetime)
    def parse_dt(val, end_of_day=False):
        if not val:
            return None
        try:
            # Try full ISO datetime first
            dt = datetime.fromisoformat(val)
        except Exception:
            try:
                d = datetime.strptime(val, '%Y-%m-%d').date()
                dt = datetime.combine(d, time.max if end_of_day else time.min)
            except Exception:
                return None
        # Make timezone-aware in current timezone
        return django_timezone.make_aware(dt) if django_timezone.is_naive(dt) else dt

    dt_after = parse_dt(date_after, end_of_day=False)
    dt_before = parse_dt(date_before, end_of_day=True)
    
    # Apply date filters if provided
    if dt_after:
        useful_feedbacks = useful_feedbacks.filter(created_at__gte=dt_after)
        base_feedbacks = base_feedbacks.filter(created_at__gte=dt_after)
    if dt_before:
        useful_feedbacks = useful_feedbacks.filter(created_at__lte=dt_before)
        base_feedbacks = base_feedbacks.filter(created_at__lte=dt_before)
    
    # Annotate users with the 3 core ranking factors
    users_with_counts = users.annotate(
        # Factor 1: Count of useful comments (highest weight)
        useful_feedback_count=Count(
            'feedbacks',
            filter=Q(
                feedbacks__in=useful_feedbacks
            )
        ),
        # Factor 2: Total feedbacks given by user
        total_feedback_count=Count(
            'feedbacks',
            filter=Q(
                feedbacks__in=base_feedbacks
            )
        ),
        # Factor 3: Most recent feedback date for recency calculation
        last_feedback_date=Max(
            'feedbacks__created_at',
            filter=Q(
                feedbacks__in=base_feedbacks
            )
        ),
        # Average rating given by user (for display purposes)
        average_rating_given=Avg(
            'feedbacks__rating',
            filter=Q(
                feedbacks__is_spam=False,
                feedbacks__rating__isnull=False
            )
        )
    ).filter(
        total_feedback_count__gte=int(min_feedbacks)
    )
    
    # Calculate User Ranking Score based on 3 factors
    from datetime import timezone
    
    ranked_users = []
    for user in users_with_counts:
        # Factor 1: Count of useful comments (HIGHEST WEIGHT - 50%)
        useful_score = user.useful_feedback_count * 0.5
        
        # Factor 2: Total feedbacks given by user (MEDIUM WEIGHT - 30%)
        total_score = user.total_feedback_count * 0.3
        
        # Factor 3: Recency bonus (LOWEST WEIGHT - 20%)
        if user.last_feedback_date:
            days_since_last = (django_timezone.now() - user.last_feedback_date).days
            # Recent activity gets higher recency score
            if days_since_last <= 7:  # Within a week
                recency_score = 10 * 0.2  # Maximum recency bonus
            elif days_since_last <= 30:  # Within a month
                recency_score = 5 * 0.2  # Medium recency bonus
            else:  # More than a month
                recency_score = 1 * 0.2  # Minimum recency bonus
        else:
            recency_score = 0
        
        # Calculate final ranking score
        ranking_score = useful_score + total_score + recency_score
        
        ranked_users.append({
            'user': user,
            'ranking_score': round(ranking_score, 2),
            'useful_score': round(useful_score, 2),
            'total_score': round(total_score, 2),
            'recency_score': round(recency_score, 2)
        })
    
    # Sort by selected key
    key_map = {
        'score': 'ranking_score',
        'useful': 'useful_score',
        'total': 'total_score',
        'recency': 'recency_score',
    }
    sort_key = key_map.get(order_by, 'ranking_score')
    ranked_users.sort(key=lambda x: x[sort_key], reverse=(order_dir != 'asc'))
    
    # Apply limit
    if limit:
        ranked_users = ranked_users[:int(limit)]
    
    # Serialize the results
    ranked_data = []
    for i, item in enumerate(ranked_users, 1):
        user_data = UserSerializer(item['user']).data
        user_data.update({
            'rank': i,
            'ranking_score': item['ranking_score'],
            'useful_score': item['useful_score'],
            'total_score': item['total_score'],
            'recency_score': item['recency_score'],
            'total_feedback_count': item['user'].total_feedback_count,
            'useful_feedback_count': item['user'].useful_feedback_count,
            'average_rating_given': round(item['user'].average_rating_given or 0, 1)
        })
        ranked_data.append(user_data)
    
    return Response({
        'rankings': ranked_data,
        'total_users_ranked': len(ranked_data),
        'algorithm_info': {
            'method': '3-Factor Ranking System',
            'components': {
                'factor_1': 'Useful comments count (50% weight) - Highest priority',
                'factor_2': 'Total feedbacks given (30% weight) - Medium priority', 
                'factor_3': 'Recency bonus (20% weight) - Lowest priority'
            },
            'recency_tiers': {
                'within_week': '2.0 points (maximum)',
                'within_month': '1.0 points (medium)',
                'over_month': '0.2 points (minimum)'
            },
            'usefulness_criteria': 'Relevant to business type and actionable'
        },
        'filters_applied': {
            'min_feedbacks': min_feedbacks,
            'date_after': date_after,
            'date_before': date_before,
            'profession': profession,
            'address': address,
            'order_by': order_by,
            'order_dir': order_dir,
            'limit': limit
        }
    })