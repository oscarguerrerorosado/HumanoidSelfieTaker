def look_up(self):

    names = list()
    times = list()
    keys = list()

    names.append("HeadPitch")
    times.append([1.16, 3.16, 6.36, 7.96])
    keys.append([-0.364774, -0.364774, -0.364774, -0.364774])

    self.motion.angleInterpolation(names, keys, times, True, _async=True)

def look_around(self):

    if self.routine_started == False:
        names = list()
        times = list()
        keys = list()

        names.append("HeadPitch")
        times.append([1.16, 3.16, 6.36, 7.96])
        keys.append([-0.364774, -0.364774, -0.364774, -0.364774])

        names.append("HeadYaw")
        times.append([1.16, 3.16, 4.76, 6.36, 7.96])
        keys.append([-0.00349066, -1.02625, -0.0261799, 1.18682, -0.00349066])

        self.motion.angleInterpolation(names, keys, times, True, _async=False)

def introduction(self):

    if self.introvert == False:
        names = list()
        times = list()
        keys = list()

        names.append("LElbowRoll")
        times.append([1.16, 1.96, 2.96, 3.96, 4.96])
        keys.append([-0.169297, -1.50622, -0.169297, -1.41895, -0.169297])

        names.append("LElbowYaw")
        times.append([1.16, 1.96, 2.96, 3.96, 4.96])
        keys.append([-0.574213, -0.376991, -0.574213, -0.376991, -0.574213])

        names.append("LHand")
        times.append([1.16, 1.96, 2.96, 3.96, 4.96])
        keys.append([0.82, 0.82, 0.82, 0.82, 0.82])

        names.append("LShoulderPitch")
        times.append([1.16, 1.96, 2.96, 3.96, 4.96])
        keys.append([-1.10305, -1.10305, -1.10305, -1.10305, -1.10305])

        names.append("LShoulderRoll")
        times.append([1.16, 1.96, 2.96, 3.96, 4.96])
        keys.append([0.970403, 0.970403, 0.970403, 0.970403, 0.970403])

        self.motion.angleInterpolation(names, keys, times, True, _async=True)

    else:

        names = list()
        times = list()
        keys = list()

        names.append("LElbowRoll")
        times.append([1.32, 1.92, 2.72, 3.32])
        keys.append([-1.22871, -1.22871, -1.22871, -1.22871])

        names.append("LElbowYaw")
        times.append([1.32, 1.92, 2.72, 3.32])
        keys.append([-0.79587, -1.81514, -0.79587, -1.81514])

        names.append("LHand")
        times.append([1.32, 1.92, 2.72, 3.32])
        keys.append([0.98, 0.98, 0.98, 0.98])

        names.append("LShoulderPitch")
        times.append([1.32, 1.92, 2.72, 3.32])
        keys.append([-0.165806, -0.165806, -0.165806, -0.165806])

        names.append("LWristYaw")
        times.append([1.32, 1.92, 2.72, 3.32])
        keys.append([1.19381, 1.19381, 1.19381, 1.19381])

        self.motion.angleInterpolation(names, keys, times, True, _async=True)

def show_gopro(self):

    names = list()
    times = list()
    keys = list()

    names.append("RElbowRoll")
    times.append([1.16, 1.72, 2.32, 2.88])
    keys.append([0.998328, 0.998328, 0.998328, 0.76969])

    names.append("RElbowYaw")
    times.append([1.16, 1.72, 2.32, 2.88])
    keys.append([0.364774, 0.364774, 0.364774, 0.364774])

    names.append("RHand")
    times.append([1.16, 1.72, 2.32, 2.88])
    keys.append([0.02, 0.02, 0.02, 0.02])

    names.append("RShoulderPitch")
    times.append([1.16, 1.72, 2.32, 2.88])
    keys.append([-0.258309, -0.258309, -0.258309, -0.258309])

    self.motion.angleInterpolation(names, keys, times, True, _async=True)

def gather_people(self):

    if self.introvert == False:

        names = list()
        times = list()
        keys = list()

        names.append("LElbowRoll")
        times.append([1.4, 2.2, 3, 3.8])
        keys.append([-0.780162, -1.52367, -0.780162, -1.52367])

        names.append("LElbowYaw")
        times.append([1.4, 2.2, 3, 3.8])
        keys.append([-0.98262, -0.98262, -0.98262, -0.98262])

        names.append("LHand")
        times.append([1.4, 2.2, 3, 3.8])
        keys.append([0.82, 0.15, 0.86, 0.23])

        names.append("LShoulderPitch")
        times.append([1.4, 2.2, 3, 3.8])
        keys.append([0.558505, 0.544543, 0.558505, 0.544543])

        names.append("LShoulderRoll")
        times.append([1.4, 2.2, 3, 3.8])
        keys.append([0.333358, 0.333358, 0.333358, 0.333358])

        names.append("LWristYaw")
        times.append([1.4, 2.2, 3, 3.8])
        keys.append([-1.65283, -1.65283, -1.65283, -1.65283])

        names.append("RElbowRoll")
        times.append([1.4, 2.2, 3, 3.8])
        keys.append([0.780162, 1.52367, 0.780162, 1.52367])

        names.append("RElbowYaw")
        times.append([1.4, 2.2, 3, 3.8])
        keys.append([0.98262, 0.98262, 0.98262, 0.98262])

        names.append("RHand")
        times.append([1.4, 2.2, 3, 3.8])
        keys.append([0.82, 0.15, 0.86, 0.23])

        names.append("RShoulderPitch")
        times.append([1.4, 2.2, 3, 3.8])
        keys.append([0.558505, 0.544543, 0.558505, 0.544543])

        names.append("RShoulderRoll")
        times.append([1.4, 2.2, 3, 3.8])
        keys.append([-0.333358, -0.333358, -0.333358, -0.333358])

        names.append("RWristYaw")
        times.append([1.4, 2.2, 3, 3.8])
        keys.append([1.65283, 1.65283, 1.65283, 1.65283])

        self.motion.angleInterpolation(names, keys, times, True, _async=True)

    else:

        names = list()
        times = list()
        keys = list()

        names.append("LElbowRoll")
        times.append([1.88, 2.92, 3.76, 4.8, 5.72])
        keys.append([-0.200713, -1.08036, -0.200713, -1.08036, -0.200713])

        names.append("LElbowYaw")
        times.append([2.92, 4.8])
        keys.append([-1.7558, -1.7558])

        names.append("LHand")
        times.append([1.88, 2.92, 3.76, 4.8, 5.72])
        keys.append([0.95, 0.3, 0.95, 0.3, 0.95])

        names.append("LShoulderPitch")
        times.append([1.88, 3.76, 5.72])
        keys.append([-0.555015, -0.555015, -0.555015])

        names.append("LWristYaw")
        times.append([1.88, 3.76, 5.72])
        keys.append([-1.28631, -1.28631, -1.28631])

        self.motion.angleInterpolation(names, keys, times, True, _async=True)

def take_selfie_posture(self):
    names = list()
    keys = list()
    times = 3

    names.append("HeadPitch")
    keys.append([-0.154478])

    names.append("HeadYaw")
    keys.append([self.HeadYaw])

    names.append("RElbowRoll")
    keys.append([0.167552])

    names.append("RElbowYaw")
    keys.append([-0.42586])

    names.append("RShoulderPitch")
    keys.append([-0.411898])

    names.append("RShoulderRoll")
    keys.append([self.RShoulderRoll])

    self.motion.angleInterpolation(names, keys, times, True, _async=True)

def keep_selfie_posture(self):

    names = list()
    keys = list()

    if self.count_calibrations > 15:
        time = 0.5
    else:
        time = 0.005

    names.append("HeadPitch")
    keys.append([-0.154478])

    names.append("HeadYaw")
    keys.append([self.HeadYaw])

    names.append("RElbowRoll")
    keys.append([0.167552])

    names.append("RElbowYaw")
    keys.append([-0.42586])

    names.append("RShoulderPitch")
    keys.append([-0.411898])

    names.append("RShoulderRoll")
    keys.append([self.RShoulderRoll])

    self.motion.angleInterpolation(names, keys, time, True, _async=True)

def take_selfie_ready(self):

    names = list()
    times = list()
    keys = list()

    names.append("HeadPitch")
    times.append([1])
    keys.append([-0.154478])

    names.append("HeadYaw")
    times.append([1, 2.48, 3.84])
    keys.append([-0.962512, -0.962512, -1.162512])

    names.append("RElbowRoll")
    times.append([1, 2.48, 3.84])
    keys.append([0.167552, 0.167552, 0.167552])

    names.append("RElbowYaw")
    times.append([1, 2.48, 3.84])
    keys.append([-0.42586, -0.42586, -0.42586])

    names.append("RShoulderPitch")
    times.append([1, 2.48, 3.84])
    keys.append([-0.311898, -0.411898, -0.411898])

    self.motion.angleInterpolation(names, keys, times, True, _async=True)

def bow_posture(self):

    if self.introvert == False:

        names = list()
        times = list()
        keys = list()

        names.append("HeadPitch")
        times.append([2.68, 3.64, 5.52])
        keys.append([-0.294961, 0.261799, -0.0610865])

        names.append("HipPitch")
        times.append([2.68, 3.64, 5.52])
        keys.append([-1.03847, -1.03847, -0.0314159])

        names.append("LElbowRoll")
        times.append([2.68, 3.64])
        keys.append([-0.44855, -0.44855])

        names.append("LElbowYaw")
        times.append([2.68, 3.64])
        keys.append([-0.31765, -0.31765])

        names.append("LShoulderPitch")
        times.append([2.68, 3.64])
        keys.append([2.08567, 2.08567])

        names.append("LShoulderRoll")
        times.append([2.68, 3.64])
        keys.append([0.00872665, 0.00872665])

        names.append("RElbowRoll")
        times.append([2.68, 3.64])
        keys.append([1.56207, 1.56207])

        names.append("RElbowYaw")
        times.append([2.68, 3.64])
        keys.append([0.18326, 0.18326])

        names.append("RHand")
        times.append([5.52])
        keys.append([0.39])

        names.append("RShoulderPitch")
        times.append([2.68, 3.64])
        keys.append([0.806342, 0.806342])

        names.append("RShoulderRoll")
        times.append([2.68, 3.64])
        keys.append([-0.00872665, -0.00872665])

        names.append("RWristYaw")
        times.append([2.68, 3.64])
        keys.append([0.146608, 0.146608])

        self.motion.angleInterpolation(names, keys, times, True, _async=True)

    else:

        names = list()
        times = list()
        keys = list()

        names.append("HeadPitch")
        times.append([2.88])
        keys.append([0.445059])

        names.append("HipPitch")
        times.append([2.88])
        keys.append([-0.584685])

        names.append("LShoulderPitch")
        times.append([2.88])
        keys.append([2.08567])

        names.append("RElbowYaw")
        times.append([2.88])
        keys.append([1.22522])

        names.append("RShoulderPitch")
        times.append([2.88])
        keys.append([2.08567])

        self.motion.angleInterpolation(names, keys, times, True, _async=True)

def disappeared(self):

    names = list()
    times = list()
    keys = list()

    names.append("HeadPitch")
    times.append([2.44])
    keys.append([-0.293215])

    names.append("LElbowRoll")
    times.append([2.44])
    keys.append([-1.39626])

    names.append("LElbowYaw")
    times.append([2.44])
    keys.append([-2.08567])

    names.append("LHand")
    times.append([2.44])
    keys.append([0.98])

    names.append("LShoulderPitch")
    times.append([2.44])
    keys.append([1.4015])

    names.append("LShoulderRoll")
    times.append([2.44])
    keys.append([0.787143])

    names.append("LWristYaw")
    times.append([2.44])
    keys.append([-1.23395])

    names.append("RElbowRoll")
    times.append([2.44])
    keys.append([1.39626])

    names.append("RElbowYaw")
    times.append([2.44])
    keys.append([2.08567])

    names.append("RHand")
    times.append([2.44])
    keys.append([0.98])

    names.append("RShoulderPitch")
    times.append([2.44])
    keys.append([1.39626])

    names.append("RShoulderRoll")
    times.append([2.44])
    keys.append([-0.785398])

    names.append("RWristYaw")
    times.append([2.44])
    keys.append([1.5708])

    self.motion.angleInterpolation(names, keys, times, True, _async=True)