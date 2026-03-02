import sys
import cv2
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton
from PyQt5.QtGui import QImage, QPixmap
from PyQt5.QtCore import QTimer


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Vigilance Surveillance System")
        self.setGeometry(200, 100, 800, 600)

        # Video Screen
        self.video_label = QLabel(self)
        self.video_label.setGeometry(80, 50, 640, 480)

        # Buttons
        self.start_btn = QPushButton("Start Camera", self)
        self.start_btn.move(200, 540)
        self.start_btn.clicked.connect(self.start_camera)

        self.stop_btn = QPushButton("Stop Camera", self)
        self.stop_btn.move(400, 540)
        self.stop_btn.clicked.connect(self.stop_camera)

        # Face Detector
        self.face = cv2.CascadeClassifier(
            cv2.data.haarcascades +
            "haarcascade_frontalface_default.xml"
        )

        self.cap = None
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)

    # START CAMERA
    def start_camera(self):
        self.cap = cv2.VideoCapture(0)
        self.timer.start(30)

    # UPDATE FRAME
    def update_frame(self):
        ret, frame = self.cap.read()

        if ret:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.face.detectMultiScale(gray, 1.3, 5)

            for (x, y, w, h) in faces:
                cv2.rectangle(frame,
                              (x, y),
                              (x+w, y+h),
                              (0,255,0),
                              2)

            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            h, w, ch = frame.shape
            img = QImage(frame.data, w, h,
                         ch*w,
                         QImage.Format_RGB888)

            self.video_label.setPixmap(
                QPixmap.fromImage(img)
            )

    # STOP CAMERA
    def stop_camera(self):
        self.timer.stop()
        if self.cap:
            self.cap.release()
        self.video_label.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())