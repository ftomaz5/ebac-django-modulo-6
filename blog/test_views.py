def test_home_responde_hello_world(client):
    resposta = client.get("/home")
    assert resposta.status_code == 200
    assert resposta.content == b"Hello World"
