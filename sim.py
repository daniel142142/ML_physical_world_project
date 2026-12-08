import numpy as np
import matplotlib.pyplot as plt

class Stroke:
    def __init__(self, catch_deg, stroke_length):
        self.catch_deg = catch_deg
        self.stroke_length = stroke_length        # handle travel along the boat, m
        self.inboard = 0.88                       # pin to handle, m, this will be optimised
        
        self.finish_deg = self.finish_angle()      # keep the stroke length fixed
       

        # Blade
        self.blade_area = 0.075                   # m^2, will be changed
        self.water_density = 1000                 # kg/m^3
        self.C_stall = 2.0                        # drag coefficient when stalled
        self.C_lift = 1.2                         # coefficient in the lift phase may need to be changed
        self.stall_start = 40                     # deg
        self.stall_end = 110                      # deg both from paper
        self.u = 1.5                              # blade speed through water, m/s (fixed for now) need to be changed for force

        # Boat and timing
        self.m = 94                               # boat + rower, kg
        self.k = 3.4                              # hull drag constant
        self.dt = 0.01                            # time step, s
        self.T = 60 / 32                          # one stroke at 32 strokes per minute, s, this will be optised
        self.drive_time = 0.75                    # time spend in drive this is just an assumption
        self.v = 4.0  



    def finish_angle(self):
        """calculate the finish angle based on catch angle and stroke length"""
        c = np.cos(np.radians(self.catch_deg)) - self.stroke_length / self.inboard
        if abs(c) > 1:
            raise ValueError("No finish angle")
        return np.degrees(np.arccos(c))


    def blade_force(self, alpha):
        #F = ½ · C · ρ · A · u²
        # C is coeficcent may not be correct, depends on angle 
        
        if alpha >= 40 and alpha <= 110:
            return 0.5 * 2.0* self.water_density * (self.u**2) * self.blade_area * np.sin(np.radians(alpha))
        return 0.5 *1.2* self.water_density * (self.u**2) * self.blade_area

    def simulate(self, n_stokes=20):
        """simulate speed over stokes"""
        v = self.v
        strokes = []
        for i in range(n_stokes):
            speeds = []
            t = 0
            while t<self.T:
                if t < self.drive_time:
                    # angle which assumes blade moves at constant speed thorugh water (will need to be changed)
                    alpha = self.catch_deg + (self.finish_deg - self.catch_deg) * t / self.drive_time
                    # forward part of force for both blades
                    force = 2 * self.blade_force(alpha) * np.sin(np.radians(alpha))
                else:
                    force = 0 #This will  need to be negative to account for momentum of rower moving during recovery

                a = (force - self.k * v**2) / self.m
                v = v+a*self.dt
                speeds.append(v)
                t+=self.dt
            strokes.append(speeds)
        return strokes

    def plot_stroke(self, speeds):
        plt.plot(speeds)
        plt.xlabel("Time")
        plt.ylabel("Speed")
        plt.title("Rowing Simulation")
        plt.show()

    """ to do: calculate efficiency"""

    """ make blade speed through water not linear needs to account for force through the stroke"""

    """ make it so a realistic force curve is used not just linear total wattage should be constant in these force curves"""


    

s = Stroke(catch_deg=30, stroke_length=1.37)
print("finish angle:", round(s.finish_deg, 1))

strokes = s.simulate()
s.plot_stroke(strokes[10])



