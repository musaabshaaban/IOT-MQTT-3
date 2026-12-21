import paho.mqtt.client as PahoMQTT

class MySubscriber():
    
    def __init__(self, clientID, topic, broker):
        self.clientID = clientID
        self._paho_mqtt = PahoMQTT.Client(clientID, True)
        self._paho_mqtt.on_connect = self.myOnConnect 
        self._paho_mqtt.on_message = self.myOnMessageReceived 
        self.topic = topic
        self.messageBroker = broker

    def start(self):
        self._paho_mqtt.connect(self.messageBroker, 1883)
        self._paho_mqtt.loop_start()
        self._paho_mqtt.subscribe(self.topic, 2)

    def stop (self): 
        self._paho_mqtt.unsubscribe(self.topic) 
        self._paho_mqtt.loop_stop() 
        self._paho_mqtt.disconnect()
    
    def myOnConnect(self, paho_mqtt, userdata, flags, rc):
        print ("Connected to %s with result code: %d" % (self.messageBroker, rc))
    
    def myOnMessageReceived (self, paho_mqtt , userdata, msg):
        print ("Topic:'" + msg.topic+"', QoS: '"+str(msg.qos)+"' Message: '"+str(msg.payload) + "'")