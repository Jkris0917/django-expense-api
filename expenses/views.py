from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Sum
from .models import Expense
from .serializers import ExpenseSerializer

@api_view(['GET','POST'])
def expense_list(request):
    
    if request.method == 'GET':
        expenses = Expense.objects.all()
        
        category = request.query_params.get('category', None)
        max_amount = request.query_params.get('max_amount', None)
        min_amount = request.query_params.get('min_amount', None)

        if category:
            expenses = Expense.objects.filter(category__icontains=category)
        if max_amount:
            expenses = expenses.filter(amount__lte=max_amount)
        if min_amount:
            expenses = expenses.filter(amount__gte=min_amount)
            
        serializer = ExpenseSerializer(expenses, many=True)
        return Response(serializer.data)
    
    if request.method == 'POST':
        serializer = ExpenseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET','PUT','DELETE'])
def expense_detail(request,pk):
    try:
        expense = Expense.objects.get(pk=pk)
    except Expense.DoesNotExist:
        return Response({"error": f"Expense {pk} not found"}, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = ExpenseSerializer(expense)
        return Response(serializer.data)
    
    if request.method == 'PUT':
        serializer = ExpenseSerializer(expense, data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'DELETE':
        expense.delete()
        return Response(
            {"message": "Deleted successfully", "id":pk}
        )

@api_view(['GET'])
@permission_classes([AllowAny])
def summary(request):
    
    if request.method == 'GET':
        expenses = Expense.objects.all()
        by_category = expenses.values('category').annotate(total=Sum('amount'))
        
        return Response({
            "total_expenses": expenses.count(),
            "total_amount": expenses.aggregate(total=Sum('amount'))['total'] or 0,
            "by_category": list(by_category)
        })
        
