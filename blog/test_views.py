import pytest
from django.urls import reverse

from .models import Post


@pytest.fixture
def posts(django_user_model):
    author = django_user_model.objects.create_user(username="autor")
    published = Post.objects.create(
        title="Post publicado", slug="publicado", body="Texto completo.",
        author=author, status=Post.Status.PUBLISHED,
    )
    draft = Post.objects.create(
        title="Post privado", slug="rascunho", body="Rascunho.", author=author,
    )
    return published, draft


@pytest.mark.django_db
def test_home_lista_so_posts_publicados(client, posts):
    response = client.get(reverse("home"))
    assert response.status_code == 200
    assert "blog/index.html" in [t.name for t in response.templates]
    assert b"Post publicado" in response.content
    assert b"Post privado" not in response.content


@pytest.mark.django_db
def test_detalhe_mostra_o_texto(client, posts):
    published, _ = posts
    response = client.get(reverse("post_detail", args=[published.pk]))
    assert response.status_code == 200
    assert "blog/post_detail.html" in [t.name for t in response.templates]
    assert b"Texto completo." in response.content


@pytest.mark.django_db
def test_detalhe_de_rascunho_nao_abre(client, posts):
    _, draft = posts
    assert client.get(reverse("post_detail", args=[draft.pk])).status_code == 404
