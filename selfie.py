import qi
import argparse
import sys
import time
import random
import liblo
import Gestures
from ConfigParser import ConfigParser
parser2 = ConfigParser()
parser2.read('config.ini')

class selfie(object):
    """ A class to react to HumanTracked and PeopleLeft events """


    def __init__(self, app):
        """
        Initialisation of qi framework and event detection.
        """
        super(selfie, self).__init__()

        if parser2.get('Personality', 'gest_intro') == "Yes":
            self.introvert = True
        else:
            self.introvert = False


        try:
            app.start()
        except RuntimeError:
            print ("Can't connect to Naoqi at ip \"" + args.ip + "\" on port " +
                   str(args.port) + ".\n")

            sys.exit(1)

        session = app.session
        self.subscribers_list = []
        self.vocabulary = ["Yes", "No", "Ready"]

        # SUBSCRIBING SERVICES

        self.tts = session.service("ALTextToSpeech")
        self.memory = session.service("ALMemory")
        self.motion = session.service("ALMotion")
        self.sonar = session.service("ALSonar")
        self.sonar.subscribe("selfie")
        self.face_detection = session.service("ALFaceDetection")
        self.face_detection.subscribe("selfie")
        self.battery = session.service("ALBattery")
        # self.basic_awareness = session.service("ALBasicAwareness")
        self.posture_service = session.service("ALRobotPosture")
        self.engagement_zones = session.service("ALEngagementZones")
        self.engagement_zones.setSecondLimitDistance(2.5)
        self.engagement_zones.setFirstLimitDistance(1.5)
        self.engagement_zones.setLimitAngle(90)
        self.asr = session.service("ALSpeechRecognition")
        self.asr.setVocabulary(self.vocabulary, False)
        self.awareness = session.service("ALBasicAwareness")
        self.awareness.setEnabled(False)
        self.posture = session.service("ALRobotPosture")

        self.got_face = False
        self.routine_started = False
        self.got_speech = False
        self.answer = False
        self.answerYes = False
        self.answerReady = False
        self.pictureTaken = False
        self.afterReady = False

        self.obstacle = False
        self.n_obstacle = 0

        self.GoproRecog = False
        self.RShoulderRoll = -0.451721
        self.HeadYaw = -0.462512
        self.count_calibrations = 0
        self.GPwidth = 0
        self.acc_GPwidth = 0
        self.num_GPwidth = 0

        self.perc_GPrecog = 0
        self.num_tryface = 0
        self.num_GPfaces = 0

        self.GPframed = False
        self.minpix = float(parser2.get('Gopro Settings', 'minpix'))
        self.maxpix = float(parser2.get('Gopro Settings', 'maxpix'))

        self.server = liblo.Server(3333)
        self.server.add_method(None, None, self.fallback)

        self.BackSonarDist = float(parser2.get('Sensors', 'backsonardist'))
        self.YesConfi = float(parser2.get('Sensors', 'yesconfi'))
        self.NoConfi = float(parser2.get('Sensors', 'noconfi'))
        self.ReadyConfy = float(parser2.get('Sensors', 'readyconfi'))
        self.Volume = float(parser2.get('Settings', 'volume')) / 100
        self.tts.setVolume(self.Volume)



    def create_callbacks(self):
        # self.connect_callback("ALPeoplePerception/JustArrived", self.person_perceived)
        # self.connect_callback("ALBasicAwareness/HumanTracked", self.on_human_tracked)
        # self.connect_callback("ALBasicAwareness/HumanLost", self.on_people_left)
        self.connect_callback("EngagementZones/PersonEnteredZone1", self.zone_1)
        # self.connect_callback("EngagementZones/PersonEnteredZone2",
        #                       self.zone_2)
        # self.connect_callback("EngagementZones/PersonEnteredZone3",
        #                       self.zone_3)
        self.connect_callback("FaceDetected", self.face_detected)
        self.connect_callback("ALMotion/MoveFailed", self.move_failed)

        self.connect_callback("WordRecognized", self.word_detected)

        return

    def connect_callback(self, event_name, callback_func):
        """ connect a callback for a given event """
        #print "Callback connection"
        subscriber = self.memory.subscriber(event_name)
        subscriber.signal.connect(callback_func)
        self.subscribers_list.append(subscriber)
        #print ("list of callbacks: ", subscribers_list)

        return

    def fallback(self, path, args, types, src):
        #print("message '%s' received from '%s'" % (path, src.url))
        for a, t in zip(args, types):
            #print("argument of type '%s': %s" % (t, a))

            if a != "[0, 0]":
                a = eval(a)
                self.GPwidth = a[0]
                #self.GPheight = a[1]

    def gopro_facerecog(self):
        self.server.recv(100)
        self.num_tryface = self.num_tryface + 1
        if self.GPwidth != 0:
            self.num_GPfaces = self.num_GPfaces + 1
        self.perc_GPrecog = (self.num_GPfaces *100) / self.num_tryface
        print "Center of mass: " + str(self.GPwidth), "Face recogniced: " + str(self.perc_GPrecog) + "%"

        return self.perc_GPrecog


    def shoulder_calibration(self):
        print "shoulder calibration"
        self.GPwidth = 0
        self.acc_GPwidth = 0    #Accumulated width
        self.num_GPwidth = 0    #Number of accumulations
        self.mean_GPwidth = 0   #Mean width


        for i in range(10):
            self.server.recv(100)
            if self.GPwidth > 0:
                self.acc_GPwidth = self.acc_GPwidth + self.GPwidth  # Start to accumulate widths
                self.num_GPwidth = self.num_GPwidth + 1             # Defining number of accumulations

        if self.num_GPwidth > 0:
            self.mean_GPwidth = self.acc_GPwidth / self.num_GPwidth # Defining mean width (accumulated width / num acumulations)
        else:
            self.mean_GPwidth = 0

        print "self.mean_GPwidth: " + str(self.mean_GPwidth) + ", self.minpix: " + str(self.minpix) + ", self.maxpix: " + str(self.maxpix)


        if self.mean_GPwidth > self.maxpix and self.RShoulderRoll > -0.70:
            self.RShoulderRoll = self.RShoulderRoll - 0.02
            self.HeadYaw = self.HeadYaw - 0.02
            print 'moving rightward'
            if self.RShoulderRoll < -0.70:
                print "MAX RIGHT: " + str(self.RShoulderRoll)

        if 0 < self.mean_GPwidth < self.minpix and self.RShoulderRoll < -0.001:
            self.RShoulderRoll = self.RShoulderRoll + 0.02
            self.HeadYaw = self.HeadYaw + 0.02
            print 'moving leftward', self.RShoulderRoll
            if self.RShoulderRoll > -0.001:
                print "MIN LEFT: " + str(self.RShoulderRoll)

        if self.minpix < self.mean_GPwidth < self.maxpix:
            print 'Face centred'
            self.GPframed = True




    # def person_perceived(self, value):
    #     print "person detected"
    #     self.pepper_speak("Person percieved, ready the death ray.")
    #     position_human = self.get_people_perception_data(value)
    #     [x, y, z] = position_human
    #     print "The tracked person with ID", value, "is at the position:", \
    #         "x=", x, "/ y=", y, "/ z=", z

    def zone_1(self, id):
        data = self.memory.getData("EngagementZones/PeopleInZone1")
        print "Zone 1 id data ------" + str(data)
        self.pepper_speak("Lets back up a bit so I can see you better")
    #
    # def zone_2(self, id):
    #     data = self.memory.getData("EngagementZones/PeopleInZone2")
    #     print "Zone 2 id data ------" + str(data)
    #     self.pepper_speak("You or me?")
    #
    # def zone_3(self, id):
    #     data = self.memory.getData("EngagementZones/PeopleInZone3")
    #     print "Zone 3 id data ------" + str(data)
    #     self.pepper_speak("You get this one")

    def move_failed(self, value):
        """ callback for event MoveFailed """
        print "Move Failed -----", value
        self.obstacle = True
        self.n_obstacle = self.n_obstacle + 1
        print "self.n_obstacle: " + str(self.n_obstacle)

    def pepper_speak(self, msg):
        sentence = "\RSPD=" + str(100) + "\ "
        sentence += "\VCT=" + str(100) + "\ "
        sentence += msg
        sentence += "\RST\ "
        self.tts.say(str(sentence))

        return

    def get_people_perception_data(self, id_person_tracked):
        """
            return information related to the person who has the id
            "id_person_tracked" from People Perception
        """
        memory_key = "PeoplePerception/Person/" + str(id_person_tracked) + \
                     "/PositionInWorldFrame"
        return self.memory.getData(memory_key)

    def cleanUp(self):
        # stopping the dialog engine
        # self.alDialog.unsubscribe('remote_commands')
        # # Deactivating the topic
        # self.alDialog.deactivateTopic(self.topic_name)
        # self.tactilegesture.disconnect(self.s1)
        # now that the dialog engine is stopped and there are no more activated topics,
        # we can unload our topic and free the associated memory
        # self.alDialog.unloadTopic(self.topic_name)
        self.motion.stopMove()

        return

    def read_detected_faces(self):
        data = self.memory.getData("FaceDetected")
        if not data:
            return False
        elif data:
            frame_torso = data[2]
            frame_robot = data[3]
            theta = data[3]
            pprint(theta)
            return theta

    def turn_around(self):
        rand = random.choice(list(range(-3, 3, 1)))
        print "turning around: " + str(rand)
        self.motion.moveTo(0, 0, rand)

        if self.n_obstacle > 3:
            print "Going backward and turning around"
            self.motion.moveTo(-0.5, 0, 0)
            self.motion.moveTo(0, 0, 3.14)
            self.n_obstacle = 0

        if self.n_obstacle > 1:
            print "turning around completely"
            self.motion.moveTo(0, 0, -3.14)

    def random_movement(self):
        explorator = int(parser2.get('Settings', 'explorator'))
        min = explorator - explorator/2
        max = explorator + explorator/2
        theta = random.choice(list(range(-7, 7, 1)))/10.0
        forward_distance = random.choice(list(range(min, max, 1)))/10.0
        if self.obstacle == True:
            self.turn_around()
            self.obstacle = False
        else:
            self.motion.moveTo(forward_distance, 0, theta, _async=True)
        print forward_distance





    #--------- END OF POSTURES ----------

    def read_laser(self):
        shovel_1x = self.memory.getData("Device/SubDeviceList/Platform/LaserSensor/Front/Shovel/Seg01/X/Sensor/Value")
        shovel_1y = self.memory.getData("Device/SubDeviceList/Platform/LaserSensor/Front/Shovel/Seg01/Y/Sensor/Value")
        shovel_2x = self.memory.getData("Device/SubDeviceList/Platform/LaserSensor/Front/Shovel/Seg02/X/Sensor/Value")
        shovel_2y = self.memory.getData("Device/SubDeviceList/Platform/LaserSensor/Front/Shovel/Seg02/Y/Sensor/Value")
        shovel_3x = self.memory.getData("Device/SubDeviceList/Platform/LaserSensor/Front/Shovel/Seg03/X/Sensor/Value")
        shovel_3y = self.memory.getData("Device/SubDeviceList/Platform/LaserSensor/Front/Shovel/Seg03/Y/Sensor/Value")

        vert_r_x = self.memory.getData(
            "Device/SubDeviceList/Platform/LaserSensor/Front/Vertical/Right/Seg01/X/Sensor/Value")
        vert_r_y = self.memory.getData(
            "Device/SubDeviceList/Platform/LaserSensor/Front/Vertical/Right/Seg01/Y/Sensor/Value")

        vert_l_x = self.memory.getData(
            "Device/SubDeviceList/Platform/LaserSensor/Front/Vertical/Left/Seg01/X/Sensor/Value")
        vert_l_y = self.memory.getData(
            "Device/SubDeviceList/Platform/LaserSensor/Front/Vertical/Left/Seg01/Y/Sensor/Value")

        infra_right = self.memory.getData("Device/SubDeviceList/Platform/InfraredSpot/Right/Sensor/Value")
        infra_left = self.memory.getData("Device/SubDeviceList/Platform/InfraredSpot/Left/Sensor/Value")

        sonar_back = self.memory.getData("Device/SubDeviceList/Platform/Back/Sonar/Sensor/Value")
        sonar_front = self.memory.getData("Device/SubDeviceList/Platform/Front/Sonar/Sensor/Value")

        print "Shovel/Seg01/X --- " + str(shovel_1x)
        print "Shovel/Seg01/Y --- " + str(shovel_1y)
        print "Shovel/Seg02/X --- " + str(shovel_2x)
        print "Shovel/Seg02/Y --- " + str(shovel_2y)
        print "Shovel/Seg03/X --- " + str(shovel_3x)
        print "Shovel/Seg03/Y --- " + str(shovel_3y)
        print "Vert/Right/X   --- " + str(vert_r_x)
        print "Vert/Right/Y   --- " + str(vert_r_y)
        print "Vert/Left/X    --- " + str(vert_l_x)
        print "Vert/Left/Y    --- " + str(vert_l_y)
        print "Infrared/Right --- " + str(infra_right)
        print "Infrared/Left  --- " + str(infra_left)
        print "Sonar/Front    --- " + str(sonar_front)
        print "Sonar/Back     --- " + str(sonar_front)

    def read_sonar(self):
        data = self.memory.getData("Device/SubDeviceList/Platform/Back/Sonar/Sensor/Value")
        print "Sonar ----->     " + str(data)
        return data

    def face_detected(self, value):
        """ callback for event FaceDetected """
        #print "entered face detected"
        if not value:  # empty value when the face disappears
            #print "no faces detected"
            pass
        if value and not self.got_face and self.afterReady == False:  # only speak the first time a face appears
            self.got_face = True

            # print "I saw a face!"
            Gestures.introduction(self)
            self.pepper_speak(parser2.get('Voice_Message', 'face_detected'))


            theta = value[3][5]
            # print "frame robot"
            # pprint(value[3])
            # print "frame torso"
            # pprint(value[2])
            self.routine_started = True

            self.motion.moveTo(0, 0, theta, _async=False)

        if value and not self.got_face and self.afterReady == True:
            self.got_face = True
            self.awareness.setEnabled(True)
            self.awareness.setTrackingMode("Head")

            # self.introvert_get_attention()
            # self.pepper_speak("Would you like to take a selfie with me?")
            # self.introvert_gather_more()
            # self.pepper_speak("Gather round, flesh bags")

    def word_detected(self, value):
        '''Callback for event WordDetected'''
        if not value:  # empty value when no speech detected
            pass
        elif value[0] == 'No' and value[1] > self.NoConfi and not self.answer:
            self.answer = True
            self.asr.unsubscribe("selfie")
            self.pepper_speak(parser2.get('Voice_Message', 'selfie_rejected'))
            print value


        elif value[0] == 'Yes' and value[1] > self.YesConfi and not self.answer:
            self.answer = True
            self.answerYes = True
            self.asr.unsubscribe("selfie")

        elif value[0] == 'Ready' and value[1] > self.ReadyConfy and self.answer:
            print value
            self.answerReady = True
            self.asr.unsubscribe("selfie")

        #print "end of word detection"


    def take_picture(self):

        counter = 0
        count = 0

        if counter == 0 and self.answerReady == False:
            Gestures.take_selfie_ready(self)
            time.sleep(3)
            Gestures.take_selfie_ready(self)
            self.asr.subscribe("selfie")
            self.pepper_speak(parser2.get('Voice_Message', 'selfie_ready1'))
            counter = counter + 1
            for i in range(10):
                self.gopro_facerecog()
                time.sleep(0.4)

        if counter == 1 and self.answerReady == False:
            Gestures.take_selfie_ready(self)
            self.pepper_speak(parser2.get('Voice_Message', 'selfie_ready2'))
            counter = counter + 1
            for i in range(10):
                self.gopro_facerecog()
                time.sleep(0.4)

        if counter == 2 and self.answerReady == False:
            Gestures.take_selfie_ready(self)
            self.pepper_speak(parser2.get('Voice_Message', 'selfie_ready3'))
            time.sleep(5)
            for i in range(5):
                self.gopro_facerecog()
                time.sleep(0.4)

        if self.answerReady == True:
            Gestures.take_selfie_posture(self)
            #time.sleep(1)
            for i in range(10):
                self.gopro_facerecog()
            print "Face recognition: " + str(self.gopro_facerecog()) + "%"
            print self.num_tryface
            print self.num_GPfaces

            if self.perc_GPrecog > 40:
                self.GoproRecog = True
                print "GOPRO RECOG TRUE"
            Gestures.take_selfie_posture(self)

            if self.GoproRecog == False:
                time.sleep(2)
                Gestures.take_selfie_posture(self)

            else:
                self.pepper_speak("Let's frame the photo!")
                print "self.perc_GPrecog: " + str(self.perc_GPrecog)
                print "Let's frame the photo!"
                while self.GPframed == False:
                    print "framed false"
                    self.shoulder_calibration()
                    self.count_calibrations = self.count_calibrations + 1
                    Gestures.keep_selfie_posture(self)
                if self.GPframed == True:
                    Gestures.take_selfie_posture(self)
                    print "framed true"
                    self.pepper_speak("Smile!")
                    self.GPframed = False

            self.answerReady = False
            Gestures.take_selfie_posture(self)
            self.pepper_speak("3...")
            time.sleep(1)
            self.pepper_speak("2...")
            Gestures.take_selfie_posture(self)
            time.sleep(1)
            self.pepper_speak("1...")
            Gestures.take_selfie_posture(self)
            time.sleep(1)
            self.pepper_speak("Go pro capture")
            self.pictureTaken = True
            time.sleep(3)

        else:
            #self.asr.unsubscribe("selfie")
            #time.sleep(8)
            self.posture_service.goToPosture("StandInit", 0.5,)
            Gestures.look_up(self)
            self.motion.moveTo(0, 0, 3.14)
            time.sleep(3)
            if self.afterReady == True and self.got_face == False:
                Gestures.disappeared(self)
                self.pepper_speak(parser2.get('Voice_Message', 'no_ready_no_people'))
                self.routine_started = False
                self.awareness.setEnabled(False)
                self.answer = False
                self.answerYes = False
                self.got_face = False
                self.afterReady = False

            if self.afterReady == True and self.got_face == True:
                Gestures.disappeared(self)
                time.sleep(1)
                self.pepper_speak(parser2.get('Voice_Message', 'no_ready_but_people'))
                self.motion.moveTo(0, 0, 3.14)
                time.sleep(5)
                self.routine_started = False
                self.awareness.setEnabled(False)
                self.answer = False
                self.answerYes = False
                #prueba self.got_face = False
                self.afterReady = False

                #self.asr.subscribe("selfie")

                # if self.answer == True:
                #     self.asr.unsubscribe("selfie")
                #     if self.answerYes == False:
                #         time.sleep(5)
                #         self.got_face = False
                #         self.routine_started = False
                #         self.got_speech = False
                #         self.answer = False
                #         self.answerYes = False
                #         self.awareness.setEnabled(False)
                #
                # else:
                #
                #     Gestures.take_selfie_posture(self)
                #     self.sonarPeopleBehind()
                #     self.take_picture()

    def talkToMe(self):
        # Note: counter resets each call -- only first message triggers
        counter_of_Repetitions = 0

        if counter_of_Repetitions == 0 and self.answer == False:
            self.pepper_speak(parser2.get('Voice_Message', 'selfie_noanswer1'))
            counter_of_Repetitions = counter_of_Repetitions + 1
            time.sleep(5)

        if counter_of_Repetitions == 1 and self.answer == False:
            self.pepper_speak(parser2.get('Voice_Message', 'selfie_noanswer2'))
            counter_of_Repetitions = counter_of_Repetitions + 1
            time.sleep(5)

        if counter_of_Repetitions == 2 and self.answer == False:
            self.pepper_speak(parser2.get('Voice_Message', 'selfie_noanswer3'))
            self.asr.unsubscribe("selfie")
            time.sleep(8)
            self.routine_started = False
            self.awareness.setEnabled(False)
            self.got_face = False
            self.answerReady = False

    def first_approach(self):
        self.awareness.setEnabled(True)
        self.awareness.setTrackingMode("Head")
        print "awareness is enabled"

        self.pepper_speak(parser2.get('Voice_Message', 'approach'))
        # self.introvert_get_attention()
        time.sleep(2)

        Gestures.show_gopro(self)
        self.pepper_speak(parser2.get('Voice_Message', 'askforselfie'))
        self.asr.subscribe("selfie")

    def sonarPeopleBehind(self):
        print "enter sonar"
        count = 0

        while self.read_sonar() > self.BackSonarDist:
            Gestures.take_selfie_posture(self)
            count = count + 1
            time.sleep(2)
            if self.read_sonar() < self.BackSonarDist:
                Gestures.take_selfie_ready(self)
                for i in range(10):
                    self.gopro_facerecog()
                    time.sleep(0.1)
                break
            if count%4 == 0:
                self.pepper_speak(parser2.get('Voice_Message', 'people_behind'))
                Gestures.take_selfie_ready(self)
                time.sleep(2)


    def thanksForPicture(self):
        if self.pictureTaken == True:
            self.posture_service.goToPosture("StandInit", 0.5)
            self.awareness.setEnabled(True)
            self.awareness.setTrackingMode("Head")
            self.motion.moveTo(0, 0, 3.14)
            Gestures.bow_posture(self)
            self.pepper_speak(parser2.get('Voice_Message', 'selfie_thanks'))
            self.awareness.setEnabled(False)
            self.posture_service.goToPosture("StandInit", 0.5)
            self.motion.moveTo(0, 0, -3.14)


    def run(self):
        """
            this example uses the setEngagementMode, startAwareness and
            stopAwareness methods
        """
        self.motion.wakeUp()
        self.create_callbacks()
        self.posture_service.goToPosture("StandInit", 0.5)
        # loop on, wait for events until manual interruption



        try:
            print "Battery: " + str(self.battery.getBatteryCharge()) + "%"
            print self.minpix, self.maxpix
            print self.RShoulderRoll

            while True:


                #testing sonar


                time.sleep(1)
                # face_angle = self.read_detected_faces()
                counter_of_Repetitions = 0
                if self.routine_started:

                    self.first_approach() #Would you like to take a selfie with me?

                    time.sleep(5)   #add time to wait

                    self.talkToMe()         #if no answer


                    if self.answer == True:
                        print "inside human answered something"
                        if self.answerYes == False:
                            print "inside human answered no after word detection"
                            self.motion.moveTo(0, 0, 3.14) #prueba
                            time.sleep(5)
                            self.got_face = False
                            self.routine_started = False
                            self.got_speech = False
                            self.answer = False
                            self.answerYes = False
                            self.awareness.setEnabled(False)

                        else:
                            Gestures.gather_people(self)
                            self.pepper_speak(parser2.get('Voice_Message', 'selfie_approved'))
                            self.awareness.setEnabled(False)
                            print "human answer yes after word detection"

                            Gestures.take_selfie_posture(self)
                            print "after having said yes and selfie shown"

                            self.sonarPeopleBehind()

                            self.take_picture()

                            #self.awareness.setEnabled(False)

                            self.thanksForPicture()


                            time.sleep(10)

                            self.got_face = False
                            self.routine_started = False
                            self.got_speech = False
                            self.answer = False
                            self.answerYes = False
                            self.pictureTaken = False
                            self.afterReady = False


                else:
                    # if self.routine_started
                    Gestures.look_around(self)
                    self.random_movement()


        except KeyboardInterrupt:
            print "Interrupted by user, shutting down"
            self.awareness.setEnabled(False)
            self.cleanUp()
            #self.motion.rest()
            sys.exit(0)

        return


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--ip", type=str, default=parser2.get('Settings', 'ip'),
                        help="Robot IP address. On robot or Local Naoqi: use \
                        '127.0.0.1'.")
    parser.add_argument("--port", type=int, default=parser2.get('Settings', 'port'),
                        help="Naoqi port number")

    args = parser.parse_args()

    # Initialize qi framework.
    connection_url = "tcp://" + args.ip + ":" + str(args.port)
    app = qi.Application(["selfie",
                          "--qi-url=" + connection_url])

    pepper = selfie(app)
    pepper.run()
