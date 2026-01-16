from rest_framework import serializers
from .models import Feedbacks

class FeedbackSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = Feedbacks
        fields = ['id','user','username','business','rating','comment','created_at','sentiment','is_spam','is_blocked']