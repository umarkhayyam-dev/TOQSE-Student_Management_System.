from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from myapp.models import StudentDB,ContactsDB
from myapp.serializers import student_serializers,Contact_serializers
from rest_framework.decorators import action


# Create your views here.

class student_viewset(ModelViewSet):
    queryset =StudentDB.objects.all()
    serializer_class = student_serializers

    @action(detail=False, methods=['get'])
    def finding(self,request):

        course = request.GET.get('course')
        age = request.GET.get('age')
        name = request.GET.get('name')

        students = StudentDB.objects.all()

        if course:
            students = students.filter(course=course)

        if age:
            students = students.filter(age__gt=age)

        if name:
            students = students.filter(name__icontains=name)

        serializer = student_serializers(students, many=True)

        return Response(serializer.data)






class ContactViewSet(ModelViewSet):
    queryset = ContactsDB.objects.all()
    serializer_class = Contact_serializers

    @action(detail=False, methods=['post'])
    def check_mobile(self, request):

        mobile = request.data.get("contact_number")

        if ContactsDB.objects.filter(contact_number=mobile).exists():
            return Response({"message": "Mobile number already registered"})
        else:
            return Response({"message": "Mobile number not found"})