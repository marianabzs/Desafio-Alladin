import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes

class PrecoTapetesView(APIView):
    # end point para buscar preços !!!

    # decorador abaixo diz ao Swagger o que a rota espera
    @extend_schema(
        summary= "Busca preços de tapetes combinados com a data atual.",
        description= "Consulta a API externa do Aladdin e retorna os dados unificados com a data informada",
        parameters=[
            OpenApiParameter(
                name='data',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                required=True,
                description="Data atual para referência da consulta (Ex.: 2026-05-28)"
            ),
        ]
    )

    def get(self, request) -> Response:
        #captura parametro data
        data_param: str = request.query_params.get('data')

        #validação - se não tiver data, retorna erro

        if not data_param:
            return Response(
                {"erro": "O parâmetro de busca 'data' é obrigatório na URL."},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        url_externa = "https://testedefensoriapr.pythonanywhere.com/precos"

        # requisição

        try:
            # chamada com tempo limite
            resposta_externa = requests.get(url_externa, timeout=10)

            # se a resposta for algum erro, dispara uma exceção
            resposta_externa.raise_for_status()

            # conversão de resposta para JSON
            dados_aladdin = resposta_externa.json()
        
        except (requests.exceptions.RequestException, ValueError):
            # se o site da api estiver com problemas de acesso etc
            return Response(
                {"erro":"O serviço de preços de tapetes (Aladdin) está indisponível no momento, tente novamente mais tarde."},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )
        
        # unificando os dados: data + resposta
        # se os dados vierem como dicionário, a chave é add diretamente
        # caso virem como lista, a estrutura envelopa a lista e a data
        if isinstance(dados_aladdin, dict):
            dados_aladdin['data_consulta'] = data_param
            resposta_final = dados_aladdin
        else:
            resposta_final = {
                "data_consulta": data_param,
                "produtos": dados_aladdin
            }
            
        # retorna dados unificados em JSON com status 200 OK

        return Response(resposta_final, status=status.HTTP_200_OK)