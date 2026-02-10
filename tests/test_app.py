from http import HTTPStatus


def test_read_root_deve_retornar_ok_e_ola_mmundo(client):

    response = client.get('/')  # AÇÃO DO TESTE (de fato a ação)

    assert response.status_code == HTTPStatus.OK  # GARANTINDO A RESPOSTA (200)
    assert response.json() == {'message': 'Olá Mundo!'}  # GARANTINDO O RETURN
