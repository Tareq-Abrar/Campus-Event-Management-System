from modules.notifications import NotificationManager
class FakeObserver:
    def __init__(self): self.messages=[]
    def update(self,message): self.messages.append(message)
def test_observer_receives_notification():
    m=NotificationManager(); fake=FakeObserver(); m.subscribe(fake); m.notify("registered"); assert fake.messages==["registered"]
