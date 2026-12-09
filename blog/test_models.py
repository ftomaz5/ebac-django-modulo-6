from datetime import datetime

import pytest

from blog.models import Post


@pytest.mark.django_db
def test_post_salvo_volta_com_os_dados(django_user_model):
    autor = django_user_model.objects.create_user(username="autor_teste")
    post = Post.objects.create(
        title="Meu primeiro post",
        slug="meu-primeiro-post",
        author=autor,
        body="Texto de teste.",
    )
    salvo = Post.objects.get(pk=post.pk)

    assert salvo.title == "Meu primeiro post"
    assert salvo.slug == "meu-primeiro-post"
    assert salvo.author_id == autor.pk
    assert salvo.body == "Texto de teste."
    assert salvo.status == Post.Status.DRAFT
    assert isinstance(salvo.created, datetime)


def test_post_mostra_o_titulo():
    assert str(Post(title="Meu blog")) == "Meu blog"
