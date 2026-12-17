
import cv2

class RobotVision:

    def __init__(self):
        self.camera = None

    def start_camera(self):
        self.camera = cv2.VideoCapture(0)

        if not self.camera.isOpened():
            print("ROBO: Camera not detected!")
            return False

        print("ROBO: My camera is online!")
        return True

    def capture_image(self):
        if self.camera is None:
            return

        success, image = self.camera.read()

        if success:
            cv2.imwrite("robo_view.jpg", image)
            print("ROBO: Image captured!")
        else:
            print("ROBO: Could not capture image.")

    def stop_camera(self):
        if self.camera is not None:
            self.camera.release()
            cv2.destroyAllWindows()
            print("ROBO: Camera offline.")
