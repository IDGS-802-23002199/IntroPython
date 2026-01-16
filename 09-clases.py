class OperasBas:
    num1=0
    um2=0
    res=0

    def __init__(self):
        self.num1=0
        self.um2=0


    def suma(self):
        self.res=self.num1+self.um2
        print("La suma es: {}".format(self.res))

    def resta(self):
        self.res=self.num1-self.um2
        print("La resta es: {}".format(self(self.res)))

def main():
    obj=OperasBas()
    obj.suma()

if __name__ == "__main__":
    main()










