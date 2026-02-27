import pika
import base64
import os

def enviar_archivo(ruta_archivo):
    connection = pika.BlockingConnection(pika.ConnectionParameters(host='localhost'))
    channel = connection.channel()

    channel.queue_declare(queue='cola_multimedia')

    if not os.path.exists(ruta_archivo):
        print("Error: El archivo no existe.")
        return

    with open(ruta_archivo, "rb") as file:
        contenido_codificado = base64.b64encode(file.read())

    channel.basic_publish(
        exchange='',
        routing_key='cola_multimedia',
        body=contenido_codificado
    )

    print(f" [x] Archivo '{ruta_archivo}' enviado exitosamente.")
    
    connection.close()

if __name__ == "__main__":
    enviar_archivo("foto_ejemplo.jpg")