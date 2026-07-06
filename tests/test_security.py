from jwt import decode

from viajei_api.security import CHAVE_SECRETA, create_token


def test_jwt():

    # GIVEN; DADO
    data = {"test": "test"}
    token = create_token(data)

    # WHEN; QUANDO
    decoded = decode(token, CHAVE_SECRETA, algorithms=["HS256"])

    # THEN; ENTÃO
    assert decoded["test"] == data["test"]
    assert "exp" in decoded
