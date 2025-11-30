from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    """
    Converts Task model instances <-> JSON for API.
    Adds data validation to maintain high data integrity.

    WHY DO WE NEED THIS?
    - Frontend may send wrong values (importance 40, hours -5)
    - Dependencies must reference valid task IDs
    - Helps stop database corruption
    """

    class Meta:
        model = Task
        fields = '__all__'  # title, due_date, estimated_hours, importance, dependencies

    # ---------------------------
    # FIELD LEVEL VALIDATIONS
    # ---------------------------

    def validate_importance(self, value):
        """Importance must be between 1 and 10"""
        if value < 1 or value > 10:
            raise serializers.ValidationError(
                "Importance must be between 1 and 10."
            )
        return value

    def validate_estimated_hours(self, value):
        """Effort cannot be negative or unrealistically zero"""
        if value is not None and value <= 0:
            raise serializers.ValidationError(
                "Estimated hours must be greater than 0."
            )
        return value

    # ---------------------------
    # OBJECT LEVEL VALIDATION
    # ---------------------------

    def validate(self, data):
        """
        Extra rules:
        - If dependencies exist, they must match other task IDs
        - A task cannot depend on itself (common logic bug)
        """

        dependencies = data.get("dependencies", [])
        title = data.get("title")

        # Prevent self-dependency
        if title in dependencies:
            raise serializers.ValidationError(
                {"dependencies": "Task cannot depend on itself."}
            )

        # Check valid dependency IDs exist in DB
        for dep_id in dependencies:
            if not Task.objects.filter(id=dep_id).exists():
                raise serializers.ValidationError(
                    {"dependencies": f"Dependency '{dep_id}' does not exist."}
                )

        return data
