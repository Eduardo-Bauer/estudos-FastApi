from http import HTTPStatus

from fastapi.testclient import TestClient

from aula_fastapi.app import app

client = TestClient(app)


def test_read_root_deve_retornar_ok_e_ola_mmundo():
    client = TestClient(app)  # ORGANIZAÇÃO DO TESTE

    responde = client.get('/')  # AÇÃO DO TESTE (de fato a ação)

    assert responde.status_code == HTTPStatus.OK  # GARANTINDO A RESPOSTA (200)
    assert responde.json() == {'message': 'Olá Mundo!'}  # GARANTINDO O RETURN
