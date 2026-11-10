from urllib import response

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

def possitive_assert(kit_body):
    response = sender_stand_request.post_new_client_kit(kit_body, get_new_user_token())

    assert response.status_code == 201
    assert kit_body['name'] == response.json()['name']

def negative_assert(kit_body):
    response = sender_stand_request.post_new_client_kit(kit_body, get_new_user_token())

    assert response.status_code == 400

def test_3_nombre_vacio():
    current_kit_body = get_kit_body("")
    negative_assert(current_kit_body)

def test_4_nombre_con_6_letras():
    current_kit_body = get_kit_body("Adriana")
