from http import HTTPStatus


def test_read_root_deve_retornar_ok_e_ola_mmundo(client):

    response = client.get('/')  # AÇÃO DO TESTE (de fato a ação)

    assert response.status_code == HTTPStatus.OK  # GARANTINDO A RESPOSTA (200)
    assert response.json() == {'message': 'Olá Mundo!'}  # GARANTINDO O RETURN


def test_create_user(client):
    response = client.post(
        '/users',
        json={
            'username': 'testenome',
            'email': 'eduardo@gmail.com',
            'password': 'testesenha',
        },
    )

    assert response.status_code == HTTPStatus.CREATED
    assert response.json() == {
        'id': 1,
        'username': 'testenome',
        'email': 'eduardo@gmail.com',
    }


def test_read_use(client):
    response = client.get('/users')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'users': [
            {'id': 1, 'username': 'testenome', 'email': 'eduardo@gmail.com'}
        ]
    }


def test_update_user(client):
    response = client.put(
        '/users/1',
        json={
            'id': 1,
            'username': 'pedro',
            'email': 'eduardo@gmail.com',
            'password': 'testesenha',
        },
    )

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'id': 1,
        'username': 'pedro',
        'email': 'eduardo@gmail.com',
    }


def test_update_user_404(client):
    response = client.put(
        '/users/3',
        json={
            'id': 3,
            'username': 'pedro',
            'email': 'eduardo@gmail.com',
            'password': 'testesenha',
        },
    )

    assert response.status_code == HTTPStatus.NOT_FOUND


def test_delete_user(client):
    response = client.delete('/users/1')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'message': 'Usuário deletado com sucesso'}


def test_delete_user_404(client):
    response = client.delete('/users/3')

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'Usuário não encontrado'}
