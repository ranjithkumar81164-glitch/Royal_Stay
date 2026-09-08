from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Employees
from .serializers import EmployeeSerializer


@api_view(['GET', 'POST'])
def employee_list(request):

    # GET - Get all employees
    if request.method == 'GET':

        employees = Employees.objects.all()

        serializer = EmployeeSerializer(
            employees,
            many=True
        )

        return Response(serializer.data)


    # POST - Create employee
    if request.method == 'POST':

        serializer = EmployeeSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


@api_view(['GET', 'PUT', 'DELETE'])
def employee_detail(request, id):

    try:

        employee = Employees.objects.get(id=id)

    except Employees.DoesNotExist:

        return Response(
            {"error": "Employee not found"},
            status=status.HTTP_404_NOT_FOUND
        )


    # GET - Single employee
    if request.method == 'GET':

        serializer = EmployeeSerializer(employee)

        return Response(serializer.data)


    # PUT - Update employee
    if request.method == 'PUT':

        serializer = EmployeeSerializer(
            employee,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    # DELETE - Delete employee
    if request.method == 'DELETE':

        employee.delete()

        return Response(
            {"message": "Employee deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )