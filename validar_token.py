import requests
import sys

def validar_token_mercado_pago(token):
    """
    Valida un token de Mercado Pago realizando una solicitud a la API.

    Args:
        token (str): El token de Mercado Pago a validar.

    Returns:
        None. Imprime el resultado de la validación en la consola.
    """
    # Un endpoint simple para verificar las credenciales del usuario.
    url = "https://api.mercadopago.com/users/me"

    # El token debe ser enviado en el header 'Authorization' como un Bearer token.
    headers = {
        "Authorization": f"Bearer {token}"
    }

    try:
        response = requests.get(url, headers=headers)

        # Verificar el código de estado de la respuesta
        if response.status_code == 200:
            print("✅ Token válido.")
            # Opcional: mostrar información del usuario si se desea
            # print("Datos del usuario:", response.json())
        elif response.status_code == 401 or response.status_code == 403:
            print("❌ Token inválido o expirado.")
            print(f"   Respuesta de la API ({response.status_code}): {response.json().get('message', '')}")
        else:
            print(f"⚠️ Error al validar el token. Código de estado: {response.status_code}")
            print("   Respuesta de la API:", response.text)

    except requests.exceptions.RequestException as e:
        print(f"🚨 Error de conexión. No se pudo conectar a la API de Mercado Pago.")
        print(f"   Detalles: {e}")

if __name__ == "__main__":
    # Verificar si se pasó un token como argumento en la línea de comandos
    if len(sys.argv) < 2:
        print("Uso: python validar_token.py <TU_TOKEN_DE_MERCADO_PAGO>")
        sys.exit(1)

    # El primer argumento (índice 1) es el token
    token_a_validar = sys.argv[1]

    print(f"Validando token: ...{token_a_validar[-4:]}")
    validar_token_mercado_pago(token_a_validar)
