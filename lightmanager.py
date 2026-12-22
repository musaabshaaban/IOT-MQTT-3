from mymqtt import MyMQTT
import json
import time


class LightManager:

    def __init__(self, clientID, broker, port, topic_pub, topic_sub):
        self.client = MyMQTT(clientID, broker, port, self)
        self.topic_pub = topic_pub
        self.topic_sub = topic_sub

    def start(self):
        self.client.start()
        time.sleep(1)
        self.client.mySubscribe(self.topic_sub)

    def stop(self):
        self.client.stop()

    def publish(self, status):
        senml_msg = {
            "bn" : "LightManager",
            "e": [
                {
                    "n": "led",
                    "u": None,
                    "t": time.time(),
                    "v": status

                }
            ]
        }
        self.client.myPublish(self.topic_pub, senml_msg)
    
    def notify(self, topic_sub, payload):
        msg = json.loads(payload)
        print(f'alert {msg["e"][0]["v"]}\n')


if __name__ == "__main__":
    with open("config.json", "r") as f:
        catalog = json.load(f)

    manager = LightManager("M1", catalog["broker"], catalog["port"], catalog["topic_set"], catalog["topic_alert"])
    manager.start()

    try:
        while True:
            cmd = input("\nType:\n 'on', 'off', or 'q' to quit: \n").strip().lower()
            if cmd == "q":
                break
            if cmd in ("on", "off"):
                manager.publish(cmd)
            else:
                print("\nInvalid command, Please type 'on', 'off', or 'q'")
    except KeyboardInterrupt:
        pass
    finally:
        manager.stop()



        
