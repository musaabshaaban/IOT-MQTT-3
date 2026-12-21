from mymqtt import MyMQTT
import json
import time



class LightActuator:

    def __init__(self, clientID, broker, port, topic):
        #Whenever a message arrives, call this object's notify() method.
        self.client = MyMQTT(clientID, broker, port, self)
        self.topic = topic
        self.status = "off"

    def start(self):
        self.client.start()
        time.sleep(1)
        self.client.mySubscribe(self.topic)

    def stop(self):
        self.client.stop()

    def notify(self, topic, payload):
        msg = json.loads(payload)
        event = msg["e"][0]
        new_status = event["v"]
        time_stamp = event["t"]

        if new_status in ("on", "off"):
            self.status = new_status
            print(f"[{topic}] Light turned {self.status.upper()} at {time.ctime(timestamp)}")
        else:
            print(f"Ignored invalid command: {new_status}")

        

if __name__ == "__main__":
    with open("config.json", "r") as f:
        catalog = json.load(f)

    actuator = LightActuator("L1", catalog["broker"], catalog["port"], catalog["topic"])
    actuator.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        actuator.stop()