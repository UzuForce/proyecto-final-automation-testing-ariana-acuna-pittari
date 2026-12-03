"""Pruebas de API sobre JSONPlaceholder (/posts): GET, POST, PUT, DELETE y encadenamiento."""
import pytest

from utils.data_loader import cargar_json

DATOS = cargar_json("api_posts.json")
CAMPOS_POST = {"userId": int, "id": int, "title": str, "body": str}

pytestmark = pytest.mark.api


def validar_estructura_post(post):
    """Verifica que el JSON tenga todos los campos de un post con el tipo correcto."""
    for campo, tipo in CAMPOS_POST.items():
        assert campo in post, f"Falta el campo '{campo}'"
        assert isinstance(post[campo], tipo), f"'{campo}' debería ser {tipo.__name__}"


# ----------------------------------------------------------------------- GET
def test_listar_posts(api):
    respuesta = api.get("/posts")

    assert respuesta.status_code == 200
    assert respuesta.headers["Content-Type"].startswith("application/json")
    posts = respuesta.json()
    assert isinstance(posts, list) and len(posts) == 100
    for post in posts:
        validar_estructura_post(post)


@pytest.mark.parametrize("post_id", DATOS["ids_existentes"])
def test_obtener_post_por_id(api, post_id):
    respuesta = api.get(f"/posts/{post_id}")

    assert respuesta.status_code == 200
    post = respuesta.json()
    validar_estructura_post(post)
    assert post["id"] == post_id


def test_filtrar_posts_por_usuario(api):
    respuesta = api.get("/posts", params={"userId": 3})

    assert respuesta.status_code == 200
    posts = respuesta.json()
    assert len(posts) > 0
    assert all(p["userId"] == 3 for p in posts)


@pytest.mark.negativo
@pytest.mark.parametrize("post_id", DATOS["ids_inexistentes"])
def test_post_inexistente_devuelve_404(api, post_id):
    respuesta = api.get(f"/posts/{post_id}")

    assert respuesta.status_code == 404
    assert respuesta.json() == {}


# ---------------------------------------------------------------------- POST
@pytest.mark.parametrize("nuevo_post", DATOS["nuevos_posts"], ids=lambda p: p["title"][:20])
def test_crear_post(api, nuevo_post):
    respuesta = api.post("/posts", nuevo_post)

    assert respuesta.status_code == 201
    creado = respuesta.json()
    validar_estructura_post(creado)
    assert creado["id"] == 101  # JSONPlaceholder asigna siempre el siguiente id
    for campo, valor in nuevo_post.items():
        assert creado[campo] == valor


# ----------------------------------------------------------------- PUT / DELETE
def test_actualizar_post(api):
    cambios = {"id": 1, "userId": 1, "title": "Título actualizado", "body": "Contenido actualizado"}
    respuesta = api.put("/posts/1", cambios)

    assert respuesta.status_code == 200
    assert respuesta.json() == cambios


def test_eliminar_post(api):
    respuesta = api.delete("/posts/1")

    assert respuesta.status_code == 200
    assert respuesta.json() == {}


# ------------------------------------------------------------- Encadenamiento
def test_flujo_encadenado_usuario_posts_comentarios(api):
    """Cada petición usa datos de la respuesta anterior: usuario -> sus posts -> comentarios."""
    usuario = api.get("/users/1").json()
    assert usuario["id"] == 1 and "@" in usuario["email"]

    posts = api.get("/posts", params={"userId": usuario["id"]}).json()
    assert len(posts) > 0
    primer_post = posts[0]
    assert primer_post["userId"] == usuario["id"]

    comentarios = api.get(f"/posts/{primer_post['id']}/comments")
    assert comentarios.status_code == 200
    assert len(comentarios.json()) > 0
    assert all(c["postId"] == primer_post["id"] for c in comentarios.json())


def test_flujo_encadenado_crear_y_eliminar(api):
    """Crea un post y usa el id devuelto para borrarlo."""
    creado = api.post("/posts", DATOS["nuevos_posts"][0])
    assert creado.status_code == 201
    nuevo_id = creado.json()["id"]

    borrado = api.delete(f"/posts/{nuevo_id}")
    assert borrado.status_code == 200
