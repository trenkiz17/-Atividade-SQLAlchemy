import unittest
from app import create_app


class CadastroTest(unittest.TestCase):
    def setUp(self):
        self.client = create_app('sqlite:///:memory:').test_client()

    def test_inicio(self):
        self.assertIn('primeiro aluno', self.client.get('/').text)
        self.assertIn('Cadastrar aluno', self.client.get('/insere').text)

    def test_busca(self):
        self.client.post('/insere', data={'nome':'Joana', 'nota':'8,5'})
        self.client.post('/insere', data={'nome':'Hugo', 'nota':'6'})
        page = self.client.get('/?q=Joana').text
        self.assertIn('8,50', page)
        self.assertNotIn('Hugo', page)
        self.assertIn('7,25', self.client.get('/').text)

    def test_edicao(self):
        self.client.post('/insere', data={'nome':'Ana', 'nota':'0'})
        self.assertIn('Editar aluno', self.client.get('/editar/1').text)
        self.client.post('/editar/1', data={'nome':'Bia', 'nota':'10'})
        self.assertIn('Bia', self.client.get('/').text)

    def test_validacao(self):
        for nota in ['NaN', '-2', 'abc', '']:
            resposta = self.client.post('/insere', data={'nome':'A', 'nota':nota})
            self.assertEqual(resposta.status_code, 422)
        self.assertEqual(self.client.post('/insere', data={'nome':' ', 'nota':'1'}).status_code, 422)

    def test_exclusao(self):
        self.client.post('/insere', data={'nome':'Ana', 'nota':'0'})
        self.assertEqual(self.client.get('/excluir/1').status_code, 405)
        self.assertEqual(self.client.post('/excluir/1').status_code, 302)
        self.assertEqual(self.client.get('/editar/1').status_code, 404)

    def test_ordem_e_extremos(self):
        self.client.post('/insere', data={'nome':'Ana','nota':'0'})
        self.client.post('/insere', data={'nome':'Zeca','nota':'9'})
        page = self.client.get('/?ordem=maior').text
        self.assertLess(page.index('Zeca'), page.index('Ana'))
        self.assertIn('0,00', page)
        self.assertIn('9,00', page)
        self.assertNotIn('9,00', self.client.get('/?q=Ana').text)
