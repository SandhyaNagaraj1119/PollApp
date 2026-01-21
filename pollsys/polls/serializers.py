from rest_framework import serializers
from .models import Poll, PollOption, Vote
from django.contrib.auth import get_user_model


class PollOptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = PollOption
        fields = ['id', 'option_text']


class PollSerializer(serializers.ModelSerializer):
    options = PollOptionSerializer(many=True, required=False)
    
    class Meta:
        model = Poll
        fields = ['id', 'question', 'poll_type', 'created_by', 'mentioned_user', 'options', 'created_at']
        read_only_fields = ['created_by', 'created_at']

    def create(self, validated_data):
        options_data = validated_data.pop('options', [])
        poll = Poll.objects.create(**validated_data)
        for option_data in options_data:
            PollOption.objects.create(poll=poll, **option_data)
        return poll

    def update(self, instance, validated_data):
        # Update the Poll fields
        instance.question = validated_data.get('question', instance.question)
        instance.poll_type = validated_data.get('poll_type', instance.poll_type)
        instance.mentioned_user = validated_data.get('mentioned_user', instance.mentioned_user)
        instance.save()

        # Handle nested `options` update
        options_data = validated_data.pop('options', [])
        
        # Delete existing options not included in the update
        existing_options = instance.options.all()
        existing_option_ids = [option.id for option in existing_options]
        updated_option_ids = [option.get('id') for option in options_data if option.get('id')]

        # Delete options that are not in the updated data
        for option in existing_options:
            if option.id not in updated_option_ids:
                option.delete()

        # Create or update options
        for option_data in options_data:
            option_id = option_data.get('id')
            if option_id:
                # Update existing option
                option = PollOption.objects.get(id=option_id, poll=instance)
                option.option_text = option_data.get('option_text', option.option_text)
                option.save()
            else:
                # Create new option
                PollOption.objects.create(poll=instance, **option_data)

        return instance
    
class VoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vote
        fields = '__all__'




