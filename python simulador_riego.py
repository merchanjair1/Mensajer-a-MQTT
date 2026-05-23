import json
import time
import paho.mqtt.client as mqtt

# Configuración del cliente para WebSockets
client = mqtt.Client(transport="websockets") 
TOPIC = "uide/riego/taxiche/esp32_n1/telemetria"

# Conexión al puerto 9001 de WebSockets mapeado en Docker
client.connect("localhost", 9001, 60)

# Payload estructurado según la Fase 3 de nuestro proyecto
payload = {
    "device_id": "ESP32-RIEG-01",
    "location": "Cultivo Taxiche - Lote A",
    "timestamp": "2026-05-23T22:15:00Z",
    "readings": {
        "field1_humidity_n1": 42.5,
        "field2_humidity_n2": 44.1,
        "field3_valve_status": 0,
        "field4_battery_pb": 4.12
    },
    "status": "ok"
}

# Publicación del mensaje JSON
client.loop_start()
client.publish(TOPIC, json.dumps(payload), qos=1)
print("[Python Edge] Mensaje enviado exitosamente vía WebSockets.")
time.sleep(2)
client.loop_stop()