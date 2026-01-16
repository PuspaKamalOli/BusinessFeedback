from django.shortcuts import render
from django.http import HttpResponse
from .models import Businesses
from .serializer import BusinessSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from Feedback.models import Feedbacks
from Feedback.serializer import FeedbackSerializer
from django.db.models import Count, Q, Avg, Max
from django.utils import timezone as django_timezone
import math

# Create your views here.
@api_view(['GET', 'POST'])
def business_list(request):
    if request.method == 'POST':
        serializer = BusinessSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    qs = search_businesses(
        name=request.GET.get('name'),
        location=request.GET.get('location'),
        business_type=request.GET.get('business_type'),
        is_active=request.GET.get('is_active'),
        min_rating=request.GET.get('min_rating'),
        max_rating=request.GET.get('max_rating'),
        min_reviews=request.GET.get('min_reviews'),
        max_reviews=request.GET.get('max_reviews'),
        established_after=request.GET.get('established_after'),
        established_before=request.GET.get('established_before'),
        description=request.GET.get('description'),
    )
    
    # Optional server-side Bayesian ordering for Browse Businesses
    order = request.GET.get('order')
    if order == 'bayesian':
        # Use non-spam feedbacks to compute more reliable averages
        non_spam_feedbacks = Feedbacks.objects.filter(is_spam=False)
        global_mean_val = non_spam_feedbacks.aggregate(Avg('rating'))['rating__avg']
        global_mean = float(global_mean_val) if global_mean_val is not None else 3.0

        # Annotate required stats per business
        qs = qs.annotate(
            non_spam_count=Count('feedbacks', filter=Q(feedbacks__in=non_spam_feedbacks)),
            non_spam_avg=Avg('feedbacks__rating', filter=Q(feedbacks__in=non_spam_feedbacks)),
        )

        # Category-based minimum votes (prior strength)
        category_min_votes = {
            'FOOD': 2,
            'TECH': 4,
            'HEALTH': 5,
            'EDU': 3,
        }
        default_min_votes = 3

        # Compute Bayesian score in Python and sort
        items = []
        for b in qs:
            R = float(b.non_spam_avg or 0.0)
            n = int(b.non_spam_count or 0)
            m = int(category_min_votes.get(b.business_type, default_min_votes))
            denom = float(m + n) if (m + n) > 0 else 1.0
            bayes = (float(global_mean) * m + R * n) / denom
            items.append((bayes, b))

        items.sort(key=lambda x: x[0], reverse=True)
        qs = [b for _, b in items]

    # Apply limit if specified
    limit = request.GET.get('limit')
    if limit:
        try:
            limit = int(limit)
            # If qs is a list (when bayesian ordering applied), slice list
            if isinstance(qs, list):
                qs = qs[:limit]
            else:
                qs = qs[:limit]
        except ValueError:
            pass  # If limit is not a valid integer, ignore it
    
    # Serialize maintaining order
    if isinstance(qs, list):
        serializer = BusinessSerializer(qs, many=True)
    else:
        serializer = BusinessSerializer(qs, many=True)
    return Response(serializer.data)
    

@api_view(['GET', 'PUT', 'PATCH', 'DELETE', 'POST'])
def business_detail(request, pk):
    business = get_object_or_404(Businesses, pk=pk)
    if request.method == 'GET':
        serializer = BusinessSerializer(business)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = BusinessSerializer(business, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'PATCH':
        serializer = BusinessSerializer(business, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        business.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    elif request.method == 'POST':
        serializer = BusinessSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)

@api_view(['GET'])
def business_feedbacks(request, pk):
    business = get_object_or_404(Businesses, pk=pk)
    feedbacks = Feedbacks.objects.filter(business=business)
    serializer = FeedbackSerializer(feedbacks, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def business_rankings(request):
    """
    Get businesses ranked by Bayesian average based on non-offensive feedbacks.
    Supports overall rankings and category-based rankings.
    """
    # Get query parameters
    category = request.GET.get('category')  # Optional: filter by business type
    min_reviews = request.GET.get('min_reviews', 1)
    limit = request.GET.get('limit', 10)
    
    # Filter non-spam feedbacks
    non_spam_feedbacks = Feedbacks.objects.filter(is_spam=False)
    
    # Keep these for backward-compatible API fields
    global_mean = non_spam_feedbacks.aggregate(Avg('rating'))['rating__avg'] or 3.0
    min_votes = 3
    if category:
        category_min_votes = {
            'FOOD': 2,
            'TECH': 4,
            'HEALTH': 5,
            'EDU': 3,
        }
        min_votes = category_min_votes.get(category, 3)
    
    # Start with all businesses
    businesses = Businesses.objects.all()
    
    if category:
        businesses = businesses.filter(business_type=category)
    
    # Annotate businesses with stats needed for PCR
    businesses_with_stats = businesses.annotate(
        non_offensive_review_count=Count(
            'feedbacks',
            filter=Q(feedbacks__in=non_spam_feedbacks)
        ),
        non_offensive_avg_rating=Avg(
            'feedbacks__rating',
            filter=Q(feedbacks__in=non_spam_feedbacks)
        ),
        positive_nonspam_count=Count(
            'feedbacks',
            filter=Q(feedbacks__in=non_spam_feedbacks, feedbacks__sentiment='POS')
        ),
        good_rating_count=Count(
            'feedbacks',
            filter=Q(feedbacks__in=non_spam_feedbacks, feedbacks__rating__gte=4)
        ),
        last_feedback_date=Max(
            'feedbacks__created_at',
            filter=Q(feedbacks__in=non_spam_feedbacks)
        )
    ).filter(
        non_offensive_review_count__gte=int(min_reviews)
    )
    
    # Precompute normalization for positivity volume
    max_reviews = 0
    for b in businesses_with_stats:
        if b.non_offensive_review_count and b.non_offensive_review_count > max_reviews:
            max_reviews = b.non_offensive_review_count

    # Calculate PCR score for each business
    ranked_businesses = []
    now = django_timezone.now()
    lambda_decay = 0.03  # recency decay
    z = 1.96  # 95% Wilson

    for business in businesses_with_stats:
        n = int(business.non_offensive_review_count or 0)
        avg_rating = float(business.non_offensive_avg_rating or 0.0)
        positive = int(business.positive_nonspam_count or 0)
        good = int(business.good_rating_count or 0)

        # Positivity (rate * volume normalization)
        positive_rate = (positive / n) if n > 0 else 0.0
        volume_norm = (math.log1p(n) / math.log1p(max_reviews)) if max_reviews > 0 else 0.0
        positivity = positive_rate * volume_norm

        # QualityConfidence (Wilson + avg rating)
        if n > 0:
            phat = good / n
            denom = 1 + (z*z)/n
            center = phat + (z*z)/(2*n)
            margin = z * math.sqrt((phat*(1 - phat) + (z*z)/(4*n)) / n)
            wilson = (center - margin) / denom
            wilson = max(0.0, min(1.0, wilson))
        else:
            wilson = 0.0
        quality_conf = 0.7 * wilson + 0.3 * (avg_rating / 5.0)

        # Recency (exponential decay by days since last)
        if business.last_feedback_date:
            days_since_last = (now - business.last_feedback_date).days
            recency = math.exp(-lambda_decay * max(0, days_since_last))
        else:
            recency = 0.0

        # Final PCR score
        pcr_score = 0.5 * positivity + 0.3 * quality_conf + 0.2 * recency

        ranked_businesses.append({
            'business': business,
            # Keep existing key name for frontend compatibility
            'bayesian_score': round(pcr_score, 2),
            'non_offensive_review_count': n,
            'non_offensive_avg_rating': round(avg_rating, 2)
        })
    
    # Sort by computed score (highest first)
    ranked_businesses.sort(key=lambda x: x['bayesian_score'], reverse=True)
    
    # Apply limit
    if limit:
        ranked_businesses = ranked_businesses[:int(limit)]
    
    # Serialize the results
    result_data = []
    for i, item in enumerate(ranked_businesses, 1):
        business_data = BusinessSerializer(item['business']).data
        business_data.update({
            'rank': i,
            'bayesian_score': item['bayesian_score'],
            'non_offensive_review_count': item['non_offensive_review_count'],
            'non_offensive_avg_rating': item['non_offensive_avg_rating']
        })
        result_data.append(business_data)
    
    return Response({
        'rankings': result_data,
        'total_businesses_ranked': len(result_data),
        'global_mean_rating': round(global_mean, 2),
        'min_votes_required': min_votes,
        'filters_applied': {
            'category': category,
            'min_reviews': min_reviews,
            'limit': limit
        }
    })

@api_view(['GET'])
def business_category_rankings(request):
    """
    Get business rankings by category using Bayesian average.
    Returns rankings for each business category separately.
    """
    min_reviews = request.GET.get('min_reviews', 1)
    limit_per_category = request.GET.get('limit_per_category', 5)
    
    # Filter non-spam feedbacks
    non_spam_feedbacks = Feedbacks.objects.filter(is_spam=False)
    
    # Calculate global mean
    global_mean = non_spam_feedbacks.aggregate(Avg('rating'))['rating__avg'] or 3.0
    min_votes = 3
    
    # Get all business categories
    categories = Businesses.objects.values_list('business_type', flat=True).distinct()
    
    category_rankings = {}
    
    for category in categories:
        businesses = Businesses.objects.filter(business_type=category).annotate(
            non_offensive_review_count=Count(
                'feedbacks',
                filter=Q(feedbacks__in=non_spam_feedbacks)
            ),
            non_offensive_avg_rating=Avg(
                'feedbacks__rating',
                filter=Q(feedbacks__in=non_spam_feedbacks)
            )
        ).filter(
            non_offensive_review_count__gte=int(min_reviews)
        )
        
        # Calculate Bayesian scores for this category
        category_businesses = []
        for business in businesses:
            if business.non_offensive_avg_rating is not None:
                bayesian_score = (
                    (global_mean * min_votes + business.non_offensive_avg_rating * business.non_offensive_review_count) / 
                    (min_votes + business.non_offensive_review_count)
                )
                
                category_businesses.append({
                    'business': business,
                    'bayesian_score': round(bayesian_score, 2),
                    'non_offensive_review_count': business.non_offensive_review_count,
                    'non_offensive_avg_rating': round(business.non_offensive_avg_rating, 2)
                })
        
        # Sort by Bayesian score
        category_businesses.sort(key=lambda x: x['bayesian_score'], reverse=True)
        
        # Apply limit per category
        if limit_per_category:
            category_businesses = category_businesses[:int(limit_per_category)]
        
        # Serialize results for this category
        category_data = []
        for i, item in enumerate(category_businesses, 1):
            business_data = BusinessSerializer(item['business']).data
            business_data.update({
                'rank': i,
                'bayesian_score': item['bayesian_score'],
                'non_offensive_review_count': item['non_offensive_review_count'],
                'non_offensive_avg_rating': item['non_offensive_avg_rating']
            })
            category_data.append(business_data)
        
        category_rankings[category] = {
            'rankings': category_data,
            'total_businesses': len(category_data)
        }
    
    return Response({
        'category_rankings': category_rankings,
        'global_mean_rating': round(global_mean, 2),
        'min_votes_required': min_votes,
        'filters_applied': {
            'min_reviews': min_reviews,
            'limit_per_category': limit_per_category
        }
    })

from Business.models import Businesses

def search_businesses(
    name=None, location=None, business_type=None, is_active=None,
    min_rating=None, max_rating=None, min_reviews=None, max_reviews=None,
    established_after=None, established_before=None, description=None
):
    qs = Businesses.objects.all()
    if name:
        qs = qs.filter(name__icontains=name)
    if location:
        qs = qs.filter(location__icontains=location)
    if business_type:
        qs = qs.filter(business_type__iexact=business_type)
    if is_active is not None:
        qs = qs.filter(is_active=is_active)
    if min_rating:
        qs = qs.filter(rating__gte=min_rating)
    if max_rating:
        qs = qs.filter(rating__lte=max_rating)
    if min_reviews:
        qs = qs.filter(reviews_count__gte=min_reviews)
    if max_reviews:
        qs = qs.filter(reviews_count__lte=max_reviews)
    if established_after:
        qs = qs.filter(established_date__gte=established_after)
    if established_before:
        qs = qs.filter(established_date__lte=established_before)
    if description:
        qs = qs.filter(description__icontains=description)
    return qs