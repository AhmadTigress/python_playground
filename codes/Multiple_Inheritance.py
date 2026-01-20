class Human:
    def __init__(self):
        self.num_nose = 1
        self.num_eyes = 2
    def eat(self):
        print("I can eat.")
    def work(self):
        print("I can drive")
        
class Male:
    def __init__(self):
        pass
    
    def run(self):
            print("I can run.")
    def work(self):
        print("I can fight")
        
class Boy(Human, Male):
    def jump(self):
        print("I can jump.")
        
human = Human()
human.eat()

male = Male()
male.run()

boy = Boy()
boy.jump()
boy.eat()
boy.jump()
boy.work()
Male.work(boy)
print(Boy.mro())