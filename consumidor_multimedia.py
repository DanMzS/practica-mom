import pika
import base64

def procesar_mensaje(ch, method, properties, body):
    print(" [v] Mensaje recibido. Decodificando multimedia...")
    
    contenido_binario = base64.b64decode(body)
    
    nombre_salida = "archivo_recibido.jpg"
    with open(nombre_salida, "wb") as f:
        f.write(contenido_binario)
    
    print(f" [OK] Archivo guardado como '{nombre_salida}'")
    
    ch.basic_ack(delivery_tag=method.delivery_tag)

connection = pika.BlockingConnection(pika.ConnectionParameters(host='localhost'))
channel = connection.channel()

channel.queue_declare(queue='cola_multimedia')
channel.basic_consume(queue='cola_multimedia', on_message_callback=procesar_mensaje)

print(' [*] Esperando mensajes multimedia. Para salir presiona CTRL+C')
channel.start_consuming()