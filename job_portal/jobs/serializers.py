import json
from rest_framework import serializers
from .models import jobModel


class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = jobModel
        fields = "__all__"

    def to_internal_value(self, data):
        """
        data is a QueryDict (immutable, list-based).
        Convert it to a normal dict before validation.
        """
        clean_data = {}

        for key in data.keys():
            values = data.getlist(key)

            # If single value, unwrap
            if len(values) == 1:
                value = values[0]
            else:
                value = values

            # Parse JSON fields
            if key in ["status", "category"]:
                try:
                    value = json.loads(value)
                except Exception:
                    raise serializers.ValidationError({
                        key: "Value must be valid JSON."
                    })

            clean_data[key] = value

        return super().to_internal_value(clean_data)

    def validate(self, data):
        start = data.get("start_date")
        end = data.get("end_date")

        if start and end and end < start:
            raise serializers.ValidationError(
                "End date cannot be before start date"
            )

        return data
