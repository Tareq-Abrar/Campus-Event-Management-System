class NotificationManager:
    """Observer: broadcasts a registration event to subscribed listeners."""
    def __init__(self): self.observers=[]
    def subscribe(self,observer): self.observers.append(observer)
    def notify(self,message):
        for observer in self.observers: observer.update(message)
class ConsoleListener:
    def update(self,message): print("[NOTIFICATION]",message)
