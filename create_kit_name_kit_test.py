import data
import sender_stand_request

def get_kit_body(kit_name):
    current_kit_body = data.kit_body.copy()
    current_kit_body['name'] = kit_name
    return current_kit_body
def get_new_user_token():
    response = sender_stand_request.post_new_user(data.user_body)
    token = response.json().get('authToken')
    return token

def positive_assert(kit_body):
    response = sender_stand_request.post_new_client_kit(kit_body, get_new_user_token())

    assert response.status_code == 201
    assert kit_body['name'] == response.json()['name']

def negative_assert(kit_body):
    response = sender_stand_request.post_new_client_kit(kit_body, get_new_user_token())

    assert response.status_code == 400

# 1. Nombre con 1 carácter (mínimo permitido)
def test_1_nombre_un_caracter():
    current_kit_body = get_kit_body("a")
    positive_assert(current_kit_body)


# 2. Nombre con 511 caracteres (máximo permitido)
def test_2_nombre_511_caracteres():
    current_kit_body = get_kit_body("a" * 511)
    positive_assert(current_kit_body)


# 3. Nombre vacío (0 caracteres)
def test_3_nombre_vacio():
    current_kit_body = get_kit_body("")
    negative_assert(current_kit_body)


# 4. Nombre con 512 caracteres (supera el máximo)
def test_4_nombre_512_caracteres():
    current_kit_body = get_kit_body("a" * 512)
    negative_assert(current_kit_body)


# 5. Nombre con caracteres especiales
def test_5_nombre_caracteres_especiales():
    current_kit_body = get_kit_body("№%@")
    positive_assert(current_kit_body)


# 6. Nombre con espacios
def test_6_nombre_con_espacios():
    current_kit_body = get_kit_body(" A Aaa ")
    positive_assert(current_kit_body)


# 7. Nombre con números como texto
def test_7_nombre_con_numeros():
    current_kit_body = get_kit_body("123")
    positive_assert(current_kit_body)


# 8. Solicitud sin el parámetro name
def test_8_nombre_ausente():
    current_kit_body = {}
    negative_assert(current_kit_body)


# 9. Nombre con tipo de dato incorrecto (número)
def test_9_nombre_tipo_numero():
    current_kit_body = get_kit_body(123)
    negative_assert(current_kit_body)
