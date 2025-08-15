class Instrument:
    def __init__(self, name):
        self.name = name

    def play(self):
        pass

    def stop(self):
        pass


class Guitar(Instrument):
    def play(self):
        print(self.name + " está tocando acordes.")

    def stop(self):
        print(self.name +" se acaba de detener")


class Piano(Instrument):
    def play(self):
        print(self.name + " está tocando melodías.")

    def stop(self):
        print(self.name +" se acaba de detener")

class violin(Instrument):
    def play(self):
        print(self.name +" le estan  tocando")

    def stop(self):
        print(self.name +" se acaba de detener")


violin = violin("violin antiguo")
guitar = Guitar("Guitarra acústica")
piano = Piano("Piano")

for instrument in guitar, piano, violin:
    instrument.play()
    instrument.stop()