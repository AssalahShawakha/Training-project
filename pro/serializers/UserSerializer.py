from rest_framework import serializers
from pro.models.User import User
class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8, required=False)
    old_password = serializers.CharField(write_only=True, required=False)

    class Meta:
        model = User
        fields = ['id', 'email', 'name', 'phone', 'role', 'Address', 'password', 'old_password']   
        extra_kwargs = {
            # write_only -> يظهر فقط في request 
            'password': {'write_only': True},
            'old_password': {'write_only': True}
            }

    def create(self, validated_data):
        password = validated_data.pop('password') # ازالة password لانه يجب تشفيرها قبل حفظها        
        user = User(**validated_data) 
        user.set_password(password)  # Password encryption                      
        user.save()                      
        return user
    
    def update(self, instance, validated_data):
        request_user = self.context['request'].user # أخذ المستخدم الذي بعت الطلب

        password = validated_data.pop('password', None)  
        old_password = validated_data.pop('old_password', None)
            
        if request_user == instance:    
            if password:
                if not old_password:
                    raise serializers.ValidationError({
                        "old_password": "Old password is required to change password."
                    })
                if not instance.check_password(old_password):
                    raise serializers.ValidationError({
                        "old_password": "Old password is incorrect."
                    })
                
                instance.set_password(password)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)
       
        instance.save()
        return instance
    # hatem3432 
    # talash123

    
