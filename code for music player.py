import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QFileDialog, QLabel
from PyQt5.QtMultimedia import QMediaPlayer, QMediaContent
from PyQt5.QtCore import QUrl
from PyQt5.QtGui import QIcon

class MusicPlayer(QWidget):
    def __init__(self):
        super().__init__()

        self.initUI()

    def initUI(self):
        self.setWindowTitle("Music Player")
        self.setGeometry(300, 300, 300, 200)

        layout = QVBoxLayout()
        self.setLayout(layout)

        # Add a logo image
        self.logo_label = QLabel()
        self.logo_label.setPixmap(QIcon("logo.png").pixmap(50, 50))
        layout.addWidget(self.logo_label)

        self.label = QLabel("No music selected")
        layout.addWidget(self.label)

        self.open_button = QPushButton("Open Music File")
        self.open_button.clicked.connect(self.openMusicFile)
        layout.addWidget(self.open_button)

        self.play_button = QPushButton("Play")
        self.play_button.clicked.connect(self.playMusic)
        layout.addWidget(self.play_button)

        self.stop_button = QPushButton("Stop")
        self.stop_button.clicked.connect(self.stopMusic)
        layout.addWidget(self.stop_button)

        self.forward_button = QPushButton("Forward")
        self.forward_button.clicked.connect(self.forwardMusic)
        layout.addWidget(self.forward_button)

        self.backward_button = QPushButton("Backward")
        self.backward_button.clicked.connect(self.backwardMusic)
        layout.addWidget(self.backward_button)

        self.player = QMediaPlayer()

        self.show()

    def openMusicFile(self):
        filename, _ = QFileDialog.getOpenFileName(self, "Open Music File", "", "Music Files (*.mp3 *.wav *.ogg)")
        if filename:
            self.label.setText("Music selected: " + filename)
            self.player.setMedia(QMediaContent(QUrl.fromLocalFile(filename)))

    def playMusic(self):
        self.player.play()

    def stopMusic(self):
        self.player.stop()

    def forwardMusic(self):
        self.player.setPosition(self.player.position() + 10000)

    def backwardMusic(self):
        self.player.setPosition(self.player.position() - 10000)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    music_player = MusicPlayer()
    sys.exit(app.exec_())