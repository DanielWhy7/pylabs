# Laboratory Work No. 5
# GUI

- [Theory](#theory)
  - [PyQt](#pyqt)
  - [Useful links](#useful-links)
- [Task](#task)

# Theory

## PyQt

PyQt is a library for building graphical user interfaces in Python, based on the Qt Framework.
These are the main elements you will work with when using PyQt:

### 1. QApplication
This is the main class that manages the application. It is required to create any PyQt application. Only one QApplication instance is created per application:

```py
import sys
from PyQt5.QtWidgets import QApplication

app = QApplication(sys.argv)
```

### 2. QWidget
This is the base class for all user interface objects. QWidget can be used to create windows, dialogs and other widgets.

### 3. QMainWindow
A QWidget subclass that provides the core features of a main application window. It includes menus, status bars and toolbars.

### 4. Layouts
To control the placement of widgets in a window, you can use various layout managers, such as:
- `QHBoxLayout` — horizontal placement.
- `QVBoxLayout` — vertical placement.
- `QGridLayout` — grid placement.

### 5. Widgets
PyQt provides many built-in widgets used to build the interface:
- `QPushButton` — a button.
- `QLabel` — a text label.
- `QLineEdit` — a single-line text field.
- `QTextEdit` — a multi-line text field.
- `QComboBox` — a drop-down list.
- `QCheckBox` and `QRadioButton` — selection elements.

### 6. Signals and Slots
Signals and slots are the mechanism that links actions (signals) with reactions (slots). This is the main way of handling events in PyQt. Example:

```py
button.clicked.connect(some_function)  # pressing button calls some_function
```

### 7. QDialog
Dialog windows used to collect information from the user. These can be simple modal or non-modal dialogs.

### 8. QMenuBar and QToolBar
These classes create menus and toolbars, giving users access to the various functions of your application.

### 9. QStatusBar
Used to display service information at the bottom of the main window, such as status or progress messages.

### 10. QTimer
A class that allows functions to be executed at given time intervals, which is useful for animations or periodic interface updates.

### 11. QMessageBox
Ready-made dialog windows for interacting with the user. They are used for error messages, warnings, confirmations and the like.

## Useful links

- [PyQt (doc)](https://doc.qt.io/qtforpython-5/contents.html)
- [Qt Designer](https://doc.qt.io/qt-6/qtdesigner-manual.html)

# Task

Create an application with a graphical interface that allows browsing the dataset from laboratory work No. 2. You must create a `main_window.py` file containing the graphical interface of your application. Import the image/audio file iterator from the files of the second laboratory work. Provide the ability to choose the dataset folder or the annotation file (depending on how your iterator is designed).


The application must have buttons for getting the next image/audio file from the dataset. After pressing them, the next path must be obtained through the iterator, and then the next image/audio from your dataset must be displayed in the interface of your program.

You may use `Qt Designer` to build the interface.

Variants 1-10:
- Display the image at its original size or smaller while preserving the proportions (without deformation). Use `QPixmap` to work with the image.

Variants 11-20:
- Display the title of the composition, its duration and a play/stop button. When switching to the next composition, the previous one must stop. Use `QMediaPlayer` or another compatible library to work with audio.


## Optional
Optionally, you may implement additional functionality, for example:
- Modifying the dataset (adding, removing, editing through the application).
- Features from laboratory works 2-4.
- Improving the presentation and handling of data (zoom for images, a playback track and a pause button for audio files, etc.)
- Any other functionality related to your data.

The core functionality and the clarity of the application for the user must be preserved.
