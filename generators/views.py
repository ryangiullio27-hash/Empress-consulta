from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .services import generate_lucky_day_games


class LuckyDayView(APIView):
    def get(self, request):
        quantity_param = request.query_params.get('quantity', '1')
        try:
            quantity = int(quantity_param)
        except ValueError:
            return Response({'error': 'quantity deve ser um número inteiro.'}, status=status.HTTP_400_BAD_REQUEST)
        if quantity < 1:
            return Response({'error': 'quantity deve ser maior que 0.'}, status=status.HTTP_400_BAD_REQUEST)
        if quantity > 50:
            return Response({'error': 'quantity deve ser no máximo 50.'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            games = generate_lucky_day_games(quantity)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response({'quantity': quantity, 'games': games}, status=status.HTTP_200_OK)