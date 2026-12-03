import sys
import os
import math
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFileDialog, QListWidget, QListWidgetItem,
    QSpinBox, QComboBox, QGraphicsScene, QGraphicsView,
    QGraphicsPixmapItem, QGraphicsRectItem, QGraphicsLineItem,
    QGraphicsSimpleTextItem, QMessageBox, QSplitter, QGroupBox,
    QFormLayout, QCheckBox, QFrame, QMenu, QAction
)
from PyQt5.QtGui import (
    QPixmap, QPainter, QImage, QPen, QColor, QBrush, QCursor, QFont,
    QTransform
)
from PyQt5.QtCore import Qt, QRectF, QSize, QPointF, QSizeF, QLineF
from PyQt5.QtPrintSupport import QPrinter, QPrintDialog, QPrintPreviewDialog
from PIL import Image


PAPER_SIZES = {
    "A4": (210, 297),
    "A5": (148, 210),
    "A3": (297, 420),
    "Letter": (216, 279),
    "10x15 см": (100, 150),
    "13x18 см": (130, 180),
}

HANDLE_SIZE = 10


DARK_STYLE = """
QWidget {
    background-color: #1e1e1e;
    color: #d4d4d4;
    font-family: "Segoe UI", "Helvetica Neue", sans-serif;
    font-size: 13px;
}
QMainWindow { background-color: #1e1e1e; }
QGroupBox {
    border: 1px solid #3a3a3a;
    border-radius: 4px;
    margin-top: 14px;
    padding-top: 10px;
    font-weight: 600;
    color: #cccccc;
}
QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    padding: 0 6px;
    left: 8px;
    color: #9cdcfe;
}
QLabel { background: transparent; }
QPushButton {
    background-color: #2d2d2d;
    border: 1px solid #3a3a3a;
    border-radius: 4px;
    padding: 7px 14px;
    color: #d4d4d4;
    min-height: 20px;
}
QPushButton:hover { background-color: #3a3a3a; border-color: #4a4a4a; }
QPushButton:pressed { background-color: #252525; }
QPushButton:disabled { color: #5a5a5a; background-color: #262626; }
QPushButton:checked {
    background-color: #0e639c;
    border-color: #1177bb;
    color: #ffffff;
}
QPushButton#primary {
    background-color: #0e639c;
    border-color: #0e639c;
    color: #ffffff;
    font-weight: 600;
}
QPushButton#primary:hover { background-color: #1177bb; border-color: #1177bb; }
QPushButton#primary:pressed { background-color: #0a4d7a; }
QComboBox, QSpinBox {
    background-color: #2d2d2d;
    border: 1px solid #3a3a3a;
    border-radius: 4px;
    padding: 5px 8px;
    color: #d4d4d4;
    min-height: 20px;
}
QComboBox:hover, QSpinBox:hover { border-color: #4a4a4a; }
QComboBox::drop-down { border: none; width: 20px; }
QComboBox QAbstractItemView {
    background-color: #2d2d2d;
    border: 1px solid #3a3a3a;
    selection-background-color: #0e639c;
    selection-color: #ffffff;
    color: #d4d4d4;
    outline: none;
}
QSpinBox::up-button, QSpinBox::down-button {
    background-color: #3a3a3a; border: none; width: 16px;
}
QSpinBox::up-button:hover, QSpinBox::down-button:hover {
    background-color: #4a4a4a;
}
QListWidget {
    background-color: #252526;
    border: 1px solid #3a3a3a;
    border-radius: 4px;
    padding: 4px;
    outline: none;
}
QListWidget::item { padding: 6px 8px; border-radius: 3px; color: #d4d4d4; }
QListWidget::item:selected { background-color: #0e639c; color: #ffffff; }
QListWidget::item:hover:!selected { background-color: #2d2d2d; }
QCheckBox { spacing: 8px; color: #d4d4d4; }
QCheckBox::indicator {
    width: 16px; height: 16px;
    border: 1px solid #3a3a3a; border-radius: 3px;
    background-color: #2d2d2d;
}
QCheckBox::indicator:checked {
    background-color: #0e639c; border-color: #0e639c;
}
QCheckBox::indicator:hover { border-color: #4a4a4a; }
QSplitter::handle { background-color: #2d2d2d; width: 3px; }
QSplitter::handle:hover { background-color: #0e639c; }
QScrollBar:vertical { background: #1e1e1e; width: 12px; margin: 0; }
QScrollBar::handle:vertical {
    background: #3a3a3a; min-height: 20px; border-radius: 6px; margin: 2px;
}
QScrollBar::handle:vertical:hover { background: #4a4a4a; }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
QScrollBar:horizontal { background: #1e1e1e; height: 12px; margin: 0; }
QScrollBar::handle:horizontal {
    background: #3a3a3a; min-width: 20px; border-radius: 6px; margin: 2px;
}
QScrollBar::handle:horizontal:hover { background: #4a4a4a; }
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal { width: 0; }
QGraphicsView {
    background-color: #141414;
    border: 1px solid #3a3a3a;
    border-radius: 4px;
}
QMessageBox { background-color: #252526; }
QMessageBox QLabel { color: #d4d4d4; }
QToolTip {
    background-color: #2d2d2d; color: #d4d4d4;
    border: 1px solid #3a3a3a; padding: 4px;
}
QFrame#separator { background-color: #3a3a3a; max-height: 1px; }
QMenu {
    background-color: #252526;
    border: 1px solid #3a3a3a;
    padding: 4px;
}
QMenu::item {
    padding: 6px 24px 6px 16px;
    border-radius: 3px;
}
QMenu::item:selected {
    background-color: #0e639c;
    color: #ffffff;
}
QMenu::separator {
    height: 1px;
    background-color: #3a3a3a;
    margin: 4px 8px;
}
"""


class PhotoItem:
    def __init__(self, path, pos_mm, size_mm):
        self.path = path
        self.pos_mm = pos_mm
        self.size_mm = size_mm
        self.pixmap = QPixmap(path)
        self.graphics_item = None
        self.rotation = 0
        self.selected = False


class ZoomableView(QGraphicsView):
    def __init__(self, scene, parent=None):
        super().__init__(scene, parent)
        self.setRenderHint(QPainter.Antialiasing)
        self.setRenderHint(QPainter.SmoothPixmapTransform)
        self.setDragMode(QGraphicsView.RubberBandDrag)
        self.setTransformationAnchor(QGraphicsView.AnchorUnderMouse)
        self.setResizeAnchor(QGraphicsView.AnchorViewCenter)
        self._zoom = 1.0
        self._zoom_min = 0.1
        self._zoom_max = 8.0
        self._panning = False
        self._pan_start = None

    def wheelEvent(self, event):
        if event.modifiers() & Qt.ControlModifier:
            factor = 1.15 if event.angleDelta().y() > 0 else 1 / 1.15
            new_zoom = self._zoom * factor
            if self._zoom_min <= new_zoom <= self._zoom_max:
                self._zoom = new_zoom
                self.scale(factor, factor)
            event.accept()
        else:
            super().wheelEvent(event)

    def reset_zoom(self):
        self.resetTransform()
        self._zoom = 1.0

    def fit_page(self):
        self.fitInView(self.scene().sceneRect(), Qt.KeepAspectRatio)
        tr = self.transform()
        self._zoom = tr.m11()


class SheetScene(QGraphicsScene):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.photos = []
        self.paper_w_mm = 210
        self.paper_h_mm = 297
        self.margin_mm = 10
        self.dpi = 150
        self.ruler_items = []

    # ----- единицы -----
    def mm_to_px(self, mm):
        return mm / 25.4 * self.dpi

    def px_to_mm(self, px):
        return px / self.dpi * 25.4

    # ----- лист -----
    def set_paper(self, w_mm, h_mm, margin_mm):
        self.paper_w_mm = w_mm
        self.paper_h_mm = h_mm
        self.margin_mm = margin_mm
        self.update_scene_rect()
        self.redraw()

    def update_scene_rect(self):
        w = self.mm_to_px(self.paper_w_mm)
        h = self.mm_to_px(self.paper_h_mm)
        self.setSceneRect(-30, -30, w + 60, h + 60)

    # ----- фото -----
    def add_photo(self, path, auto_place=True):
        pix = QPixmap(path)
        if pix.isNull():
            return None
        try:
            with Image.open(path) as im:
                dpi_info = im.info.get("dpi", (96, 96))
                dpi_x = dpi_info[0] if isinstance(dpi_info, (tuple, list)) else dpi_info
                if not dpi_x or dpi_x <= 1:
                    dpi_x = 96
        except Exception:
            dpi_x = 96

        img_w_mm = pix.width() / dpi_x * 25.4
        img_h_mm = pix.height() / dpi_x * 25.4

        max_w = (self.paper_w_mm - 2 * self.margin_mm) / 2
        if img_w_mm > max_w or img_w_mm <= 0:
            img_w_mm = max_w
            img_h_mm = (pix.height() / pix.width()) * img_w_mm
        else:
            img_h_mm = (pix.height() / pix.width()) * img_w_mm

        pos = QPointF(self.margin_mm, self.margin_mm)
        if auto_place:
            pos = self._find_free_spot(img_w_mm, img_h_mm)

        photo = PhotoItem(path, pos, QSize(int(img_w_mm), int(img_h_mm)))
        self.photos.append(photo)
        self.redraw()
        return photo

    def _find_free_spot(self, w_mm, h_mm):
        step = 10
        usable_w = self.paper_w_mm - 2 * self.margin_mm
        usable_h = self.paper_h_mm - 2 * self.margin_mm
        y = self.margin_mm
        while y + h_mm <= self.margin_mm + usable_h:
            x = self.margin_mm
            while x + w_mm <= self.margin_mm + usable_w:
                rect = QRectF(x, y, w_mm, h_mm)
                if not any(self._overlaps(rect, p) for p in self.photos):
                    return QPointF(x, y)
                x += step
            y += step
        return QPointF(self.margin_mm, self.margin_mm)

    def _overlaps(self, rect, photo):
        r2 = QRectF(photo.pos_mm.x(), photo.pos_mm.y(),
                    photo.size_mm.width(), photo.size_mm.height())
        return rect.intersects(r2)

    def clear_photos(self):
        self.photos.clear()
        self.ruler_items.clear()
        self.redraw()

    # ----- выделение -----
    def selected_photos(self):
        return [p for p in self.photos if p.selected]

    def clear_selection(self):
        for p in self.photos:
            p.selected = False
        self.redraw()

    def select_photo(self, photo, additive=False):
        if not additive:
            for p in self.photos:
                p.selected = False
        if photo is not None:
            photo.selected = True
        self.redraw()

    def toggle_photo_selection(self, photo):
        if photo is None:
            return
        photo.selected = not photo.selected
        self.redraw()

    # ----- удаление / дублирование -----
    def remove_photo(self, photo):
        if photo in self.photos:
            self.photos.remove(photo)
            self.redraw()

    def remove_selected(self):
        to_remove = [p for p in self.photos if p.selected]
        for p in to_remove:
            self.photos.remove(p)
        self.redraw()
        return to_remove

    def duplicate_selected(self):
        new_photos = []
        for photo in [p for p in self.photos if p.selected]:
            clone = PhotoItem(photo.path,
                              QPointF(photo.pos_mm.x() + 5, photo.pos_mm.y() + 5),
                              QSize(photo.size_mm.width(), photo.size_mm.height()))
            clone.rotation = photo.rotation
            self.photos.append(clone)
            new_photos.append(clone)
        for p in self.photos:
            p.selected = False
        for p in new_photos:
            p.selected = True
        self.redraw()
        return new_photos

    def rotate_photo(self, photo, clockwise=True):
        if photo is None:
            return
        photo.rotation = (photo.rotation + (90 if clockwise else -90)) % 360
        if photo.rotation in (90, 270):
            w = photo.size_mm.width()
            h = photo.size_mm.height()
            photo.size_mm = QSize(h, w)
        self.redraw()

    def rotate_selected(self, clockwise=True):
        for p in self.selected_photos():
            p.rotation = (p.rotation + (90 if clockwise else -90)) % 360
            if p.rotation in (90, 270):
                w = p.size_mm.width()
                h = p.size_mm.height()
                p.size_mm = QSize(h, w)
        self.redraw()

    # ----- отрисовка -----
    def redraw(self):
        rulers = list(self.ruler_items)
        self.clear()
        self.ruler_items = []

        paper_rect = QRectF(0, 0,
                            self.mm_to_px(self.paper_w_mm),
                            self.mm_to_px(self.paper_h_mm))
        paper_item = QGraphicsRectItem(paper_rect)
        paper_item.setBrush(QColor(255, 255, 255))
        paper_item.setPen(QPen(QColor(60, 60, 60), 1))
        paper_item.setZValue(0)
        self.addItem(paper_item)

        margin_px = self.mm_to_px(self.margin_mm)
        margin_rect = QRectF(margin_px, margin_px,
                             paper_rect.width() - 2 * margin_px,
                             paper_rect.height() - 2 * margin_px)
        margin_item = QGraphicsRectItem(margin_rect)
        margin_item.setPen(QPen(QColor(150, 180, 220), 1, Qt.DashLine))
        margin_item.setBrush(QColor(0, 0, 0, 0))
        margin_item.setZValue(1)
        self.addItem(margin_item)

        for photo in self.photos:
            self._draw_photo(photo)

        for items in rulers:
            for it in items:
                self.addItem(it)
        self.ruler_items = rulers

    def _draw_photo(self, photo):
        x = self.mm_to_px(photo.pos_mm.x())
        y = self.mm_to_px(photo.pos_mm.y())
        w = self.mm_to_px(photo.size_mm.width())
        h = self.mm_to_px(photo.size_mm.height())
        rect = QRectF(x, y, w, h)

        if photo.rotation % 360 == 0:
            pix = photo.pixmap
        else:
            transform = QTransform()
            transform.rotate(photo.rotation)
            pix = photo.pixmap.transformed(transform, Qt.SmoothTransformation)

        scaled = pix.scaled(int(w), int(h), Qt.KeepAspectRatio, Qt.SmoothTransformation)
        px_item = QGraphicsPixmapItem(scaled)
        px_item.setPos(x + (w - scaled.width()) / 2, y + (h - scaled.height()) / 2)
        px_item.setZValue(2)
        px_item.setData(0, photo)
        self.addItem(px_item)
        photo.graphics_item = px_item

        # рамка: синяя, если выделено; серая в остальных случаях
        if photo.selected:
            frame_pen = QPen(QColor(14, 99, 156), 2)
        else:
            frame_pen = QPen(QColor(120, 120, 120), 1)
        frame = QGraphicsRectItem(rect)
        frame.setPen(frame_pen)
        frame.setBrush(QColor(0, 0, 0, 0))
        frame.setZValue(3)
        frame.setData(0, photo)
        self.addItem(frame)

        # маркеры ресайза — только у выделенных
        if photo.selected:
            for corner in ("tl", "tr", "bl", "br"):
                hx, hy = self._corner_pos(rect, corner)
                handle = QGraphicsRectItem(hx, hy, HANDLE_SIZE, HANDLE_SIZE)
                handle.setBrush(QColor(14, 99, 156))
                handle.setPen(QPen(QColor(200, 200, 200), 1))
                handle.setZValue(4)
                handle.setData(1, photo)
                handle.setData(2, corner)
                self.addItem(handle)

    @staticmethod
    def _corner_pos(rect, corner):
        half = HANDLE_SIZE / 2
        if corner == "tl":
            return rect.left() - half, rect.top() - half
        if corner == "tr":
            return rect.right() - half, rect.top() - half
        if corner == "bl":
            return rect.left() - half, rect.bottom() - half
        return rect.right() - half, rect.bottom() - half

    # ----- линейка -----
    def draw_ruler(self, p1_scene, p2_scene):
        dx_mm = self.px_to_mm(p2_scene.x() - p1_scene.x())
        dy_mm = self.px_to_mm(p2_scene.y() - p1_scene.y())
        length_mm = math.hypot(dx_mm, dy_mm)

        line = QGraphicsLineItem(QLineF(p1_scene, p2_scene))
        line.setPen(QPen(QColor(255, 120, 60), 2))
        line.setZValue(10)
        self.addItem(line)

        markers = []
        for pt in (p1_scene, p2_scene):
            marker = QGraphicsRectItem(pt.x() - 4, pt.y() - 4, 8, 8)
            marker.setBrush(QColor(255, 120, 60))
            marker.setPen(QPen(QColor(255, 255, 255), 1))
            marker.setZValue(11)
            self.addItem(marker)
            markers.append(marker)

        if length_mm >= 10:
            label_text = f"{length_mm / 10:.2f} см"
        else:
            label_text = f"{length_mm:.1f} мм"

        text = QGraphicsSimpleTextItem(label_text)
        text.setFont(QFont("Segoe UI", 10, QFont.Bold))
        text.setBrush(QColor(255, 200, 150))
        bg_rect = text.boundingRect()
        mid = QPointF((p1_scene.x() + p2_scene.x()) / 2,
                      (p1_scene.y() + p2_scene.y()) / 2)
        text.setPos(mid.x() - bg_rect.width() / 2, mid.y() - 22)
        text.setZValue(12)

        bg = QGraphicsRectItem(text.x() - 4, text.y() - 2,
                               bg_rect.width() + 8, bg_rect.height() + 4)
        bg.setBrush(QColor(30, 30, 30, 220))
        bg.setPen(QPen(QColor(255, 120, 60), 1))
        bg.setZValue(11.5)
        self.addItem(bg)
        self.addItem(text)

        self.ruler_items.append([line, bg, text] + markers)
        return length_mm

    def clear_rulers(self):
        self.ruler_items.clear()
        self.redraw()


class PrintManager(QMainWindow):
    def __init__(self, initial_file=None):
        super().__init__()
        self.setWindowTitle("Print Manager")
        self.resize(1280, 820)

        self.scene = SheetScene()
        self.view = ZoomableView(self.scene)

        self._tool = "select"
        self._ruler_start = None
        self._ruler_preview = None

        self._drag_mode = None
        self._drag_photo = None
        self._drag_corner = None
        self._drag_start = None
        self._initial_rect = None

        self._build_ui()
        self._connect_signals()

        self.on_paper_changed()

        self.view.mousePressEvent = self._view_mouse_press
        self.view.mouseMoveEvent = self._view_mouse_move
        self.view.mouseReleaseEvent = self._view_mouse_release
        self.view.setContextMenuPolicy(Qt.CustomContextMenu)
        self.view.customContextMenuRequested.connect(self._canvas_context_menu)

        self.view.setFocusPolicy(Qt.StrongFocus)
        self.view.keyPressEvent = self._view_key_press

        if initial_file and os.path.isfile(initial_file):
            photo = self.scene.add_photo(initial_file)
            if photo:
                self._register_photo_in_list(photo)
                self.scene.select_photo(photo)
                self.view.fit_page()

    # ----- UI -----
    def _build_ui(self):
        # верхняя панель
        toolbar = QWidget()
        tb = QHBoxLayout(toolbar)
        tb.setContentsMargins(12, 10, 12, 10)
        tb.setSpacing(8)

        title = QLabel("PRINT MANAGER")
        title.setStyleSheet(
            "font-size: 14px; font-weight: 700; color: #9cdcfe; "
            "letter-spacing: 2px; background: transparent;"
        )

        self.btn_add = QPushButton("Добавить")
        self.btn_delete = QPushButton("Удалить")
        self.btn_duplicate = QPushButton("Дублировать")
        self.btn_auto = QPushButton("Сетка")

        self.btn_ruler = QPushButton("Линейка")
        self.btn_ruler.setCheckable(True)
        self.btn_ruler.setToolTip("Измерение расстояний в см")

        self.btn_clear_rulers = QPushButton("Убрать линейки")

        self.btn_fit = QPushButton("Вписать")
        self.btn_reset = QPushButton("100%")
        self.btn_preview = QPushButton("Предпросмотр")
        self.btn_print = QPushButton("Печать")
        self.btn_print.setObjectName("primary")

        tb.addWidget(title)
        tb.addStretch()
        tb.addWidget(self.btn_add)
        tb.addWidget(self.btn_delete)
        tb.addWidget(self.btn_duplicate)
        tb.addWidget(self.btn_auto)
        tb.addSpacing(8)
        tb.addWidget(self.btn_ruler)
        tb.addWidget(self.btn_clear_rulers)
        tb.addSpacing(8)
        tb.addWidget(self.btn_fit)
        tb.addWidget(self.btn_reset)
        tb.addSpacing(16)
        tb.addWidget(self.btn_preview)
        tb.addWidget(self.btn_print)

        # левая панель
        sidebar = QWidget()
        sb = QVBoxLayout(sidebar)
        sb.setContentsMargins(12, 12, 12, 12)
        sb.setSpacing(12)

        paper_group = QGroupBox("Лист")
        pf = QFormLayout(paper_group)
        pf.setContentsMargins(12, 16, 12, 12)
        pf.setSpacing(8)

        self.paper_combo = QComboBox()
        self.paper_combo.addItems(PAPER_SIZES.keys())
        self.paper_combo.setCurrentText("A4")

        self.margin_spin = QSpinBox()
        self.margin_spin.setRange(0, 50)
        self.margin_spin.setValue(10)
        self.margin_spin.setSuffix(" мм")

        pf.addRow("Формат", self.paper_combo)
        pf.addRow("Поля", self.margin_spin)
        sb.addWidget(paper_group)

        photo_group = QGroupBox("Фотография")
        phf = QFormLayout(photo_group)
        phf.setContentsMargins(12, 16, 12, 12)
        phf.setSpacing(8)

        self.fit_mode = QComboBox()
        self.fit_mode.addItems(["Вписать", "Заполнить", "Растянуть"])

        self.keep_aspect = QCheckBox("Сохранять пропорции")
        self.keep_aspect.setChecked(True)

        phf.addRow("Режим", self.fit_mode)
        phf.addRow(self.keep_aspect)

        rot_layout = QHBoxLayout()
        self.btn_rotate_ccw = QPushButton("Против часовой")
        self.btn_rotate_cw = QPushButton("По часовой")
        rot_layout.addWidget(self.btn_rotate_ccw)
        rot_layout.addWidget(self.btn_rotate_cw)
        phf.addRow("Поворот", rot_layout)

        sb.addWidget(photo_group)

        files_group = QGroupBox("Содержимое листа")
        fl = QVBoxLayout(files_group)
        fl.setContentsMargins(12, 16, 12, 12)
        fl.setSpacing(6)

        self.file_list = QListWidget()
        self.file_list.setSelectionMode(QListWidget.ExtendedSelection)
        self.file_list.setContextMenuPolicy(Qt.CustomContextMenu)
        fl.addWidget(self.file_list)
        sb.addWidget(files_group, 1)

        # центральная область
        content = QWidget()
        cl = QVBoxLayout(content)
        cl.setContentsMargins(0, 0, 0, 0)
        cl.setSpacing(0)
        cl.addWidget(toolbar)

        sep = QFrame()
        sep.setObjectName("separator")
        sep.setFrameShape(QFrame.HLine)
        cl.addWidget(sep)

        cl.addWidget(self.view, 1)

        splitter = QSplitter(Qt.Horizontal)
        splitter.addWidget(sidebar)
        splitter.addWidget(content)
        splitter.setSizes([280, 1000])
        splitter.setStretchFactor(0, 0)
        splitter.setStretchFactor(1, 1)
        splitter.setHandleWidth(3)
        self.setCentralWidget(splitter)

    def _connect_signals(self):
        self.paper_combo.currentTextChanged.connect(self.on_paper_changed)
        self.margin_spin.valueChanged.connect(self.on_margin_changed)

        self.btn_add.clicked.connect(self.add_images)
        self.btn_delete.clicked.connect(self.delete_selected)
        self.btn_duplicate.clicked.connect(self.duplicate_selected)
        self.btn_auto.clicked.connect(self.auto_layout)

        self.btn_ruler.toggled.connect(self.on_ruler_toggled)
        self.btn_clear_rulers.clicked.connect(self.clear_rulers)

        self.btn_fit.clicked.connect(self.view.fit_page)
        self.btn_reset.clicked.connect(self.view.reset_zoom)
        self.btn_preview.clicked.connect(self.print_preview)
        self.btn_print.clicked.connect(self.print_now)

        self.btn_rotate_ccw.clicked.connect(lambda: self.rotate_selected(False))
        self.btn_rotate_cw.clicked.connect(lambda: self.rotate_selected(True))

        self.file_list.customContextMenuRequested.connect(self._list_context_menu)
        self.file_list.itemClicked.connect(self._on_list_item_clicked)

    # ----- лист -----
    def current_paper_mm(self):
        return PAPER_SIZES[self.paper_combo.currentText()]

    def on_paper_changed(self):
        w, h = self.current_paper_mm()
        self.scene.set_paper(w, h, self.margin_spin.value())
        self.view.fit_page()

    def on_margin_changed(self):
        self.scene.margin_mm = self.margin_spin.value()
        self.scene.set_paper(*self.current_paper_mm(), self.margin_spin.value())

    # ----- список файлов -----
    def _register_photo_in_list(self, photo):
        base = os.path.basename(photo.path)
        item = QListWidgetItem(base)
        item.setData(Qt.UserRole, photo)
        self.file_list.addItem(item)
        return item

    def _sync_list_selection(self):
        selected = set(id(p) for p in self.scene.selected_photos())
        for i in range(self.file_list.count()):
            item = self.file_list.item(i)
            photo = item.data(Qt.UserRole)
            item.setSelected(photo is not None and id(photo) in selected)

    def _on_list_item_clicked(self, item):
        photo = item.data(Qt.UserRole)
        if photo is None:
            return
        additive = QApplication.keyboardModifiers() & Qt.ControlModifier
        self.scene.select_photo(photo, additive=additive)

    def _list_context_menu(self, pos):
        item = self.file_list.itemAt(pos)
        if item is None:
            return
        photo = item.data(Qt.UserRole)
        if photo is None:
            return
        # если фото не выделено — выделяем только его
        if not photo.selected:
            self.scene.select_photo(photo)

        menu = QMenu(self)
        act_dup = menu.addAction("Дублировать")
        act_rot_cw = menu.addAction("Повернуть по часовой")
        act_rot_ccw = menu.addAction("Повернуть против часовой")
        menu.addSeparator()
        act_del = menu.addAction("Удалить")

        chosen = menu.exec_(self.file_list.mapToGlobal(pos))
        if chosen is None:
            return
        if chosen == act_dup:
            self.duplicate_selected()
        elif chosen == act_rot_cw:
            self.rotate_selected(True)
        elif chosen == act_rot_ccw:
            self.rotate_selected(False)
        elif chosen == act_del:
            self.delete_selected()

    # ----- холст: контекстное меню -----
    def _canvas_context_menu(self, pos):
        scene_pos = self.view.mapToScene(pos)
        photo = None
        for it in self.scene.items(scene_pos):
            p = it.data(0)
            if p is not None:
                photo = p
                break
        if photo is None:
            return
        if not photo.selected:
            self.scene.select_photo(photo)

        menu = QMenu(self)
        act_dup = menu.addAction("Дублировать")
        act_rot_cw = menu.addAction("Повернуть по часовой")
        act_rot_ccw = menu.addAction("Повернуть против часовой")
        menu.addSeparator()
        act_del = menu.addAction("Удалить")

        chosen = menu.exec_(self.view.mapToGlobal(pos))
        if chosen is None:
            return
        if chosen == act_dup:
            self.duplicate_selected()
        elif chosen == act_rot_cw:
            self.rotate_selected(True)
        elif chosen == act_rot_ccw:
            self.rotate_selected(False)
        elif chosen == act_del:
            self.delete_selected()

    # ----- действия -----
    def add_images(self):
        files, _ = QFileDialog.getOpenFileNames(
            self, "Выберите изображения", "",
            "Изображения (*.png *.jpg *.jpeg *.bmp *.tiff *.gif)")
        for f in files:
            photo = self.scene.add_photo(f)
            if photo:
                self._register_photo_in_list(photo)
        self.view.fit_page()

    def delete_selected(self):
        removed = self.scene.remove_selected()
        if not removed:
            return
        removed_ids = set(id(p) for p in removed)
        for i in range(self.file_list.count() - 1, -1, -1):
            item = self.file_list.item(i)
            photo = item.data(Qt.UserRole)
            if photo is not None and id(photo) in removed_ids:
                self.file_list.takeItem(i)

    def duplicate_selected(self):
        new_photos = self.scene.duplicate_selected()
        for p in new_photos:
            self._register_photo_in_list(p)
        self._sync_list_selection()

    def rotate_selected(self, clockwise=True):
        if not self.scene.selected_photos():
            return
        self.scene.rotate_selected(clockwise)

    def clear_sheet(self):
        self.scene.clear_photos()
        self.file_list.clear()

    def auto_layout(self):
        n = len(self.scene.photos)
        if n == 0:
            return
        w_mm, h_mm = self.current_paper_mm()
        margin = self.margin_spin.value()
        usable_w = w_mm - 2 * margin
        usable_h = h_mm - 2 * margin
        cols = max(1, int(n ** 0.5))
        rows = (n + cols - 1) // cols
        cell_w = usable_w / cols
        cell_h = usable_h / rows
        gap = 2
        for i, photo in enumerate(self.scene.photos):
            r = i // cols
            c = i % cols
            x = margin + c * cell_w + gap
            y = margin + r * cell_h + gap
            cw = cell_w - 2 * gap
            ch = cell_h - 2 * gap
            if photo.rotation in (90, 270):
                ar = photo.pixmap.height() / photo.pixmap.width()
            else:
                ar = photo.pixmap.width() / photo.pixmap.height()
            if cw / ch > ar:
                h2 = ch
                w2 = h2 * ar
            else:
                w2 = cw
                h2 = w2 / ar
            photo.pos_mm = QPointF(x + (cw - w2) / 2, y + (ch - h2) / 2)
            photo.size_mm = QSize(int(w2), int(h2))
        self.scene.redraw()
        self.view.fit_page()

    # ----- клавиатура -----
    def _view_key_press(self, event):
        if event.key() == Qt.Key_Delete:
            self.delete_selected()
            return
        if event.key() == Qt.Key_R:
            self.rotate_selected(not (event.modifiers() & Qt.ShiftModifier))
            return
        if event.key() == Qt.Key_D and (event.modifiers() & Qt.ControlModifier):
            self.duplicate_selected()
            return
        if event.key() == Qt.Key_A and (event.modifiers() & Qt.ControlModifier):
            for p in self.scene.photos:
                p.selected = True
            self.scene.redraw()
            self._sync_list_selection()
            return
        if event.key() == Qt.Key_Escape:
            self.scene.clear_selection()
            self._sync_list_selection()
            return
        QGraphicsView.keyPressEvent(self.view, event)

    # ----- линейка -----
    def on_ruler_toggled(self, checked):
        if checked:
            self._tool = "ruler"
            self.view.setCursor(QCursor(Qt.CrossCursor))
            self._drag_mode = None
        else:
            self._tool = "select"
            self.view.setCursor(QCursor(Qt.ArrowCursor))
            if self._ruler_preview is not None:
                self.scene.removeItem(self._ruler_preview)
                self._ruler_preview = None
            self._ruler_start = None

    def clear_rulers(self):
        self.scene.clear_rulers()

    # ----- мышь на холсте -----
    def _view_mouse_press(self, event):
        if event.button() == Qt.MiddleButton:
            self.view._panning = True
            self.view._pan_start = event.pos()
            self.view.setCursor(QCursor(Qt.ClosedHandCursor))
            return

        if event.button() != Qt.LeftButton:
            QGraphicsView.mousePressEvent(self.view, event)
            return

        if self._tool == "ruler":
            scene_pos = self.view.mapToScene(event.pos())
            self._ruler_start = scene_pos
            if self._ruler_preview is not None:
                self.scene.removeItem(self._ruler_preview)
            self._ruler_preview = QGraphicsLineItem(QLineF(scene_pos, scene_pos))
            self._ruler_preview.setPen(QPen(QColor(255, 120, 60), 2, Qt.DashLine))
            self._ruler_preview.setZValue(20)
            self.scene.addItem(self._ruler_preview)
            return

        scene_pos = self.view.mapToScene(event.pos())
        items = self.scene.items(scene_pos)

        # 1) маркер ресайза — только у выделенного
        for it in items:
            photo = it.data(1)
            corner = it.data(2)
            if photo is not None and corner is not None and photo.selected:
                self._drag_mode = "resize"
                self._drag_photo = photo
                self._drag_corner = corner
                self._drag_start = scene_pos
                self._initial_rect = (
                    photo.pos_mm.x(), photo.pos_mm.y(),
                    photo.size_mm.width(), photo.size_mm.height()
                )
                return

        # 2) само фото
        for it in items:
            photo = it.data(0)
            if photo is not None:
                additive = bool(event.modifiers() & Qt.ControlModifier)
                if additive:
                    self.scene.toggle_photo_selection(photo)
                else:
                    if not photo.selected:
                        self.scene.select_photo(photo)
                self._sync_list_selection()
                # начинаем перемещение
                self._drag_mode = "move"
                self._drag_photo = photo
                self._drag_start = scene_pos
                self._initial_rect = (
                    photo.pos_mm.x(), photo.pos_mm.y(),
                    photo.size_mm.width(), photo.size_mm.height()
                )
                return

        # 3) клик по пустому месту — снимаем выделение
        self.scene.clear_selection()
        self._sync_list_selection()
        QGraphicsView.mousePressEvent(self.view, event)

    def _view_mouse_move(self, event):
        if getattr(self.view, "_panning", False) and self.view._pan_start is not None:
            delta = event.pos() - self.view._pan_start
            self.view._pan_start = event.pos()
            self.view.horizontalScrollBar().setValue(
                self.view.horizontalScrollBar().value() - delta.x())
            self.view.verticalScrollBar().setValue(
                self.view.verticalScrollBar().value() - delta.y())
            return

        if self._tool == "ruler":
            if self._ruler_start is not None and self._ruler_preview is not None:
                scene_pos = self.view.mapToScene(event.pos())
                self._ruler_preview.setLine(QLineF(self._ruler_start, scene_pos))
            return

        if self._drag_mode is None:
            scene_pos = self.view.mapToScene(event.pos())
            cursor = Qt.ArrowCursor
            for it in self.scene.items(scene_pos):
                photo = it.data(1)
                corner = it.data(2)
                if photo is not None and corner is not None and photo.selected:
                    cursor = Qt.SizeFDiagCursor if corner in ("tl", "br") else Qt.SizeBDiagCursor
                    break
            self.view.setCursor(QCursor(cursor))
            QGraphicsView.mouseMoveEvent(self.view, event)
            return

        scene_pos = self.view.mapToScene(event.pos())
        dx_mm = self.scene.px_to_mm(scene_pos.x() - self._drag_start.x())
        dy_mm = self.scene.px_to_mm(scene_pos.y() - self._drag_start.y())
        x0, y0, w0, h0 = self._initial_rect
        photo = self._drag_photo

        if self._drag_mode == "move":
            photo.pos_mm = QPointF(x0 + dx_mm, y0 + dy_mm)

        elif self._drag_mode == "resize":
            corner = self._drag_corner
            if corner == "br":
                new_w = max(5, w0 + dx_mm)
                new_h = max(5, h0 + dy_mm)
                new_x, new_y = x0, y0
            elif corner == "bl":
                new_w = max(5, w0 - dx_mm)
                new_h = max(5, h0 + dy_mm)
                new_x, new_y = x0 + w0 - new_w, y0
            elif corner == "tr":
                new_w = max(5, w0 + dx_mm)
                new_h = max(5, h0 - dy_mm)
                new_x, new_y = x0, y0 + h0 - new_h
            else:
                new_w = max(5, w0 - dx_mm)
                new_h = max(5, h0 - dy_mm)
                new_x, new_y = x0 + w0 - new_w, y0 + h0 - new_h

            if self.keep_aspect.isChecked():
                if photo.rotation in (90, 270):
                    ar = photo.pixmap.height() / photo.pixmap.width()
                else:
                    ar = photo.pixmap.width() / photo.pixmap.height()
                if new_w / new_h > ar:
                    new_h = new_w / ar
                else:
                    new_w = new_h * ar
                if corner == "bl":
                    new_x = x0 + w0 - new_w
                elif corner == "tr":
                    new_y = y0 + h0 - new_h
                elif corner == "tl":
                    new_x = x0 + w0 - new_w
                    new_y = y0 + h0 - new_h

            photo.pos_mm = QPointF(new_x, new_y)
            photo.size_mm = QSize(int(new_w), int(new_h))

        self.scene.redraw()

    def _view_mouse_release(self, event):
        if event.button() == Qt.MiddleButton and getattr(self.view, "_panning", False):
            self.view._panning = False
            self.view._pan_start = None
            self.view.setCursor(QCursor(Qt.CrossCursor if self._tool == "ruler" else Qt.ArrowCursor))
            return

        if self._tool == "ruler" and self._ruler_start is not None:
            scene_pos = self.view.mapToScene(event.pos())
            if self._ruler_preview is not None:
                self.scene.removeItem(self._ruler_preview)
                self._ruler_preview = None
            if (abs(scene_pos.x() - self._ruler_start.x()) +
                    abs(scene_pos.y() - self._ruler_start.y())) > 3:
                self.scene.draw_ruler(self._ruler_start, scene_pos)
            self._ruler_start = None
            return

        self._drag_mode = None
        self._drag_photo = None
        self._drag_corner = None
        self._initial_rect = None
        if self._tool != "ruler":
            self.view.setCursor(QCursor(Qt.ArrowCursor))
        QGraphicsView.mouseReleaseEvent(self.view, event)

    # ----- печать -----
    def build_print_image(self, dpi=300):
        w_mm, h_mm = self.current_paper_mm()
        w_px = int(w_mm / 25.4 * dpi)
        h_px = int(h_mm / 25.4 * dpi)
        image = QImage(w_px, h_px, QImage.Format_ARGB32)
        image.fill(Qt.white)
        painter = QPainter(image)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setRenderHint(QPainter.SmoothPixmapTransform)

        for photo in self.scene.photos:
            x = photo.pos_mm.x() / 25.4 * dpi
            y = photo.pos_mm.y() / 25.4 * dpi
            w = photo.size_mm.width() / 25.4 * dpi
            h = photo.size_mm.height() / 25.4 * dpi
            target = QRectF(x, y, w, h)

            if photo.rotation % 360 == 0:
                base_pix = photo.pixmap
            else:
                transform = QTransform()
                transform.rotate(photo.rotation)
                base_pix = photo.pixmap.transformed(transform, Qt.SmoothTransformation)

            mode = self.fit_mode.currentIndex()
            if mode == 0:
                scaled = base_pix.scaled(int(w), int(h),
                                         Qt.KeepAspectRatio, Qt.SmoothTransformation)
                draw_rect = QRectF(x + (w - scaled.width()) / 2,
                                   y + (h - scaled.height()) / 2,
                                   scaled.width(), scaled.height())
                painter.drawPixmap(draw_rect, scaled, QRectF(scaled.rect()))
            elif mode == 1:
                ar_target = w / h
                ar_img = base_pix.width() / base_pix.height()
                if ar_img > ar_target:
                    crop_w = base_pix.height() * ar_target
                    src = QRectF((base_pix.width() - crop_w) / 2, 0,
                                 crop_w, base_pix.height())
                else:
                    crop_h = base_pix.width() / ar_target
                    src = QRectF(0, (base_pix.height() - crop_h) / 2,
                                 base_pix.width(), crop_h)
                painter.drawPixmap(target, base_pix, src)
            else:
                painter.drawPixmap(target, base_pix, QRectF(base_pix.rect()))

            painter.setPen(QPen(QColor(180, 180, 180), max(1, int(dpi / 600))))
            painter.drawRect(target)

        painter.end()
        return image

    def _apply_paper_size(self, printer):
        name = self.paper_combo.currentText()
        if name == "A4":
            printer.setPageSize(QPrinter.A4)
        elif name == "A5":
            printer.setPageSize(QPrinter.A5)
        elif name == "A3":
            printer.setPageSize(QPrinter.A3)
        elif name == "Letter":
            printer.setPageSize(QPrinter.Letter)
        else:
            w_mm, h_mm = self.current_paper_mm()
            printer.setPageSizeMM(QSizeF(w_mm, h_mm))

        w, h = self.current_paper_mm()
        printer.setOrientation(QPrinter.Landscape if w > h else QPrinter.Portrait)

    def print_preview(self):
        if not self.scene.photos:
            QMessageBox.information(self, "Нет изображений",
                                    "Добавьте изображения перед предпросмотром.")
            return
        printer = QPrinter(QPrinter.HighResolution)
        self._apply_paper_size(printer)
        preview = QPrintPreviewDialog(printer, self)
        preview.paintRequested.connect(self._print_image)
        preview.exec_()

    def print_now(self):
        if not self.scene.photos:
            QMessageBox.information(self, "Нет изображений",
                                    "Добавьте изображения перед печатью.")
            return
        printer = QPrinter(QPrinter.HighResolution)
        self._apply_paper_size(printer)
        dialog = QPrintDialog(printer, self)
        if dialog.exec_() == QPrintDialog.Accepted:
            self._print_image(printer)

    def _print_image(self, printer):
        dpi = min(printer.resolution(), 600)
        image = self.build_print_image(dpi)
        painter = QPainter(printer)
        try:
            page_rect = printer.pageRect(QPrinter.DevicePixel)
            target_size = page_rect.size().toSize()
            scaled = image.scaled(target_size, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            x = page_rect.x() + (page_rect.width() - scaled.width()) / 2.0
            y = page_rect.y() + (page_rect.height() - scaled.height()) / 2.0
            painter.drawImage(QPointF(x, y), scaled)
        finally:
            painter.end()


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet(DARK_STYLE)

    initial_file = None
    if len(sys.argv) > 1:
        candidate = sys.argv[1]
        if os.path.isfile(candidate):
            initial_file = candidate

    win = PrintManager(initial_file=initial_file)
    win.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
