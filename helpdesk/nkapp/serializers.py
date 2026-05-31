from rest_framework import serializers

from .models import Note, Ticket


class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = ('id', 'note_text', 'created_at')


class TicketCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ticket
        fields = ('customer_name', 'customer_email', 'subject', 'description')


class TicketListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ticket
        fields = ('ticket_id', 'customer_name', 'subject', 'status', 'created_at')


class TicketDetailSerializer(serializers.ModelSerializer):
    notes = NoteSerializer(many=True, read_only=True)

    class Meta:
        model = Ticket
        fields = (
            'ticket_id',
            'customer_name',
            'customer_email',
            'subject',
            'description',
            'status',
            'created_at',
            'updated_at',
            'notes',
        )


class TicketUpdateSerializer(serializers.Serializer):
    status = serializers.ChoiceField(choices=Ticket.STATUS_CHOICES, required=False)
    notes = serializers.CharField(required=False, allow_blank=False)

    def validate(self, attrs):
        if not attrs:
            raise serializers.ValidationError('Provide status, notes, or both.')
        return attrs
