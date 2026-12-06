import numpy as np
import matplotlib.pyplot as plt

class assignment7:
    def __init__(self):
        pass

    def dvdt(self,y,V):
        return -self.C * V - self.k / self.m * y

    def part2(self,C):
        y0 = 2
        v0 = 0
        self.C = C
        self.k = 3
        self.m = 2
        t = np.arange(0,20,0.1)
        self.yLog = [y0]
        self.VLog = [v0]
        for i in range(len(t) - 1):
            yNew = self.yLog[-1] + self.VLog[-1] * 0.1
            VNew = self.VLog[-1] + self.dvdt(self.yLog[-1],self.VLog[-1]) * 0.1
            self.yLog.append(yNew)
            self.VLog.append(VNew)
        plt.plot(t,self.yLog, label="y", color="r")
        plt.plot(t,self.VLog, label="V", color="b")
        plt.xlabel("Time (sec)")
        plt.ylabel("Potential or Position (J or m)")
        plt.title("Potential or Position (J or m), vs Time (sec)")
        plt.legend()
        plt.savefig("images/harmonic.png")


if __name__ == "__main__":
    assignment = assignment7()
    assignment.part2(np.sqrt(0))
