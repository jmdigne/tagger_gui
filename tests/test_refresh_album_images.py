"""Offline Qt coverage for the Refresh Table button and its image panel."""

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt6.QtGui import QColor, QImage
from PyQt6.QtWidgets import QApplication, QPushButton

from src.gui.tagger_gui import MainWindow


def test_refresh_updates_album_images_after_changing_folders(tmp_path):
    app = QApplication.instance() or QApplication([])
    window = MainWindow()
    refresh = next(
        button for button in window.findChildren(QPushButton)
        if "Rafraîchir tableau" in button.text()
    )
    try:
        for folder_name, filename in (("first", "front.png"), ("second", None), ("third", "back.png")):
            current = tmp_path / folder_name
            current.mkdir()
            if filename:
                image = QImage(16, 16, QImage.Format.Format_RGB32)
                image.fill(QColor("blue"))
                assert image.save(str(current / filename))
            window.inp_folder.setText(str(current))
            refresh.click()
            assert window._images_grid.count() == int(filename is not None)
            if filename:
                thumbnail = window._images_grid.itemAt(0).widget()
                assert filename in thumbnail.toolTip()
                assert not thumbnail.pixmap().isNull()
    finally:
        window.close()
        app.processEvents()
