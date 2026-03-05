from rest_framework.serializers import ModelSerializer
from myapp.models import StudentDB
from myapp.models import ContactsDB

class student_serializers(ModelSerializer):
    class Meta:
        model=StudentDB
        fields='__all__'
class Contact_serializers(ModelSerializer):
    class Meta:
        model=ContactsDB
        fields='__all__'