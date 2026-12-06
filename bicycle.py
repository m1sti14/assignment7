import numpy as np
import matplotlib.pyplot as plt


class bicycle:
    def __init__(self):
        self.v0 = 4
        self.m = 70
        self.P = 400
        self.dt = 0.1
        self.t = np.arange(0,200,self.dt)

    @staticmethod
    def dvdt(P,m,v):
        return P / (m * v)

    def mainCalc(self):
        vLog = [self.v0]
        for i in range(len(self.t)-1):
            dv = self.dvdt(self.P,self.m,vLog[-1])
            v = vLog[-1] + dv
            vLog.append(v)
        plt.plot(self.t,vLog,c="r")
        plt.xlabel("Time (sec)")
        plt.ylabel("Velocity (m/s)")
        plt.title("Velocity (m/s) vs Time (sec)")
        plt.savefig("images/bicycle.png")



if __name__ == "__main__":
    bike = bicycle()
    bike.mainCalc()