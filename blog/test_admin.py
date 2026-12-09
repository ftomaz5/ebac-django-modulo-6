from django.urls import reverse

from .models import Post


def test_admin_lista_post(admin_client, admin_user):
    Post.objects.create(
        title="Post de teste do painel",
        slug="post-de-teste-do-painel",
        author=admin_user,
        body="Conteudo de teste.",
    )
    resposta = admin_client.get(reverse("admin:blog_post_changelist"))
    assert resposta.status_code == 200
    assert b"Post de teste do painel" in resposta.content
