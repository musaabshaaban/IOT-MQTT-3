from mymqtt import MyMQTT
import json
import time


class LightManager:

    def __init__(self, clientID, broker, port, topic):
        self.client = MyMQTT(clientID, broker, port)
        self.topic = topic

    def start(self):
        self.client.start()
        time.sleep(1)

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
        self.client.myPublish(self.topic, senml_msg)


if __name__ == "__main__":
    with open("config.json", "r") as f:
        catalog = json.load(f)

    manager = LightManager("M1", catalog["broker"], catalog["port"], catalog["topic"])
    manager.start()

    try:
        while True:
            cmd = input("Type:\n 'on', 'off', or 'q' to quit: \n").strip().lower()
            if cmd == "q":
                break
            if cmd in ("on", "off"):
                manager.publish(cmd)
            else:
                print("Invalid command, Please type 'on', 'off', or 'q'")
    except KeyboardInterrupt:
        pass
    finally:
        manager.stop()



        
