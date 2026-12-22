from mymqtt import MyMQTT
import json
import time



class LightActuator:

    def __init__(self, clientID, broker, port, topic_sub, topic_pub):
        #Whenever a message arrives, call this object's notify() method.
        self.client = MyMQTT(clientID, broker, port, self)
        self.topic_sub = topic_sub
        self.topic_pub = topic_pub
        self.status = "off"

    def start(self):
        self.client.start()
        time.sleep(1)
        self.client.mySubscribe(self.topic_sub)

    def stop(self):
        self.client.stop()

    def notify(self, topic, payload):
        msg = json.loads(payload)
        event = msg["e"][0]
        new_status = event["v"]
        timestamp = event["t"]

        if new_status in ("on", "off"):
            if new_status == self.status:
                self.publish(new_status)
            else:
                self.status = new_status
                print(f"[{topic}] Light turned {self.status.upper()} at {time.ctime(timestamp)}")
        else:
            print(f"Ignored invalid command: {new_status}\n")

    def publish(self, status):
        senml_msg = {
            "bn": "lightactuator",
            "e": [{
                "n": "alert",
                "u": None,
                "t": time.time(),
                "v": f"status same as before {status}"
            }]
        }
        self.client.myPublish(self.topic_pub, senml_msg)

        

if __name__ == "__main__":
    with open("config.json", "r") as f:
        catalog = json.load(f)

    actuator = LightActuator("L1", catalog["broker"], catalog["port"], catalog["topic_set"], catalog["topic_alert"])
    actuator.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        actuator.stop()