from sqlalchemy import select

from aula_fastapi.models import User


def test_create_user(session):
    user = User(username='eduardo', email='edu@gmail.com', password='123')

    session.add(user)
    session.commit()
    response = session.scalar(
        select(User).where(User.email == 'edu@gmail.com')
    )

    assert user.id == 1
    assert response.username == 'eduardo'
