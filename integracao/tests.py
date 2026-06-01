from unittest.mock import patch
import requests
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

class PrecoTapetesTests(APITestCase):
    def setUp(self):
        # testes unitários p/ endpoint
        self.url = reverse('preco-tapetes')
        self.data_teste = "2026-06-01" # data fictícia

    def test_busca_precos_sem_data_retorna_erro_400(self):
        # api barra a requisição se usuário não preencher data
        resposta = self.client.get(self.url)

        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("erro", resposta.data)
        self.assertEqual(resposta.data["erro"], "O parâmetro de busca 'data' é obrigatório na URL.")

    # o patch abaixo vai interceptar qualquer chamada de 'requests.get' dentro de views.py
    # e substituir por um objeto falso (mock) que nós controlamos
    @patch('integracao.views.requests.get')
    def test_busca_precos_com_sucesso(self, mock_get):
        """
        garante que a API unifique os dados corretamente
        """
        # JSON fictício 
        mock_get.return_value.json.return_value = {"tapetes": [{"id": 1, "nome": "Tapete Voador", "preco": 1500}]}
        mock_get.return_value.status_code = 200

        # requisição para API passando a data na Query String (?data=...)
        resposta = self.client.get(self.url, {'data': self.data_teste})

        # asserts/verificações
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data['data_consulta'], self.data_teste)
        self.assertIn('tapetes', resposta.data)

    @patch('integracao.views.requests.get')
    def test_busca_precos_quando_api_externa_cai_retorna_503(self, mock_get):
        """
        API trata o erro amigavelmente se a API externa do Aladdin falhar ou cair
        """
        # o método .get simulado é forçado a disparar a exceção de erro de conexão
        mock_get.side_effect = requests.exceptions.RequestException()

        resposta = self.client.get(self.url, {'data': self.data_teste})

        self.assertEqual(resposta.status_code, status.HTTP_503_SERVICE_UNAVAILABLE)
        self.assertIn("erro", resposta.data)
        self.assertTrue(resposta.data["erro"])