import copy
import random

class Hat:
    def __init__(self,**kwargs):
        self.contents = []
        for i in kwargs:
            while kwargs[i]>0:
                self.contents.append(i)
                kwargs[i]-=1     

    def draw(self,num):
        cont = self.contents
        l = []
        while num>0 and cont != []:
            r = random.randint(0,len(cont)-1)
            l.append(cont[r])
            del cont[r]
            num-=1
        return l

def experiment(hat, expected_balls, num_balls_drawn, num_experiments):
    success = 0
    for i in range(num_experiments):
        new_hat = copy.deepcopy(hat)
        drawn = new_hat.draw(num_balls_drawn)
        d = {}
        for j in drawn:
            if j in d:
                d[j] += 1
            else:
                d[j] = 1
        for j in expected_balls:
            if j not in d:
                break
            if expected_balls[j] > d[j]:
                break
        else:
            success += 1
    return success/num_experiments


hat = Hat(black=6, red=4, green=3)
probability = experiment(hat=hat,
                  expected_balls={'red':2,'green':1},
                  num_balls_drawn=5,
                  num_experiments=2000)
print(probability)