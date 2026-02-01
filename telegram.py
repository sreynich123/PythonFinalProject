import requests

toked = '7630936920:AAEbEI5iREZ4hnCUS2LEsi4Vd6A_wiI0JcE'


def sendVideo(chat_id: str, video: str) ->dict:
    """

    :param chat_id:
    :param video:
    :return:
    ex. chat_id = '@su413_group: image_url = "https://fakestoreapi.com/img/71-3HjGNDUL._AC_SY879._SX._UX._SY._UY_.jpg"'
    ex. caption = '<strong>Name: Sreynich</strong>\n'
    """
    url = f"https://api.telegram.org/bot{toked}/sendVideo"
    payload = {
        "chat_id": chat_id,
        "video": video,
        "parse_mode": "HTML",
    }

    r = requests.post(url, data=payload)
    return r.json()


def sendDocument(chat_id: str, document: str) ->dict:
    """

    :param chat_id:
    :param document:
    :return:
    ex. chat_id = '@su413_group: image_url = "https://fakestoreapi.com/img/71-3HjGNDUL._AC_SY879._SX._UX._SY._UY_.jpg"'
    ex. caption = '<strong>Name: Samnang</strong>\n'
    """
    url = f"https://api.telegram.org/bot{toked}/sendDocument"
    payload = {
        "chat_id": chat_id,
        "document": document,
    }

    r = requests.post(url, data=payload)
    return r.json()


def sendMessage(chat_id: str, message: str) ->dict:
    """

    :param chat_id:
    :param message:
    :return:
    ex. chat_id = '@su413_group: image_url = "https://fakestoreapi.com/img/71-3HjGNDUL._AC_SY879._SX._UX._SY._UY_.jpg"'
    ex. message = '<strong>Name: Samnang</strong>\n'
    """
    url = f"https://api.telegram.org/bot{toked}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "HTML"
    }
    r = requests.post(url, data=payload)
    return r.json()


def sendPhoto(chat_id: str, image_url: str, caption: str) ->dict:
    """

    :param chat_id:
    :param image_url:
    :param caption:
    :return:
    ex. chat_id = '@su413_group: image_url = "https://fakestoreapi.com/img/71-3HjGNDUL._AC_SY879._SX._UX._SY._UY_.jpg"'
    ex. caption = '<strong>Name: Samnang</strong>\n'
    """
    url = f"https://api.telegram.org/bot{toked}/sendPhoto"
    payload = {
        "chat_id": chat_id,
        "photo": image_url,
        "caption": caption,
        "parse_mode": "HTML"
    }
    r = requests.post(url, data=payload)
    return r.json()









