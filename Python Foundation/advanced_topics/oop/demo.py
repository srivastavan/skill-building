class computer:

    brand = "HP"

    # instance methods
    def __init__(self, cpu, ram, ssd):
        print("init called")
        self.cpu = cpu
        self.ram = ram
        self. ssd = ssd

    def config(self):
        print("Config is ", self.cpu, self.ram, self.ssd)

    @classmethod
    def info(cls):
        print(cls.brand)

    @staticmethod
    def gb_to_bytes(gb):
        print("GB to bytes is", 1024 ** 3 * gb)


comp1 = computer("i5", "16GB", "1TB")
comp1.config()
comp2 = computer("i9", "96GB", "2TB")
comp2.config()

computer.info()
computer.gb_to_bytes(16)
