from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QScrollArea,
)
from PySide6.QtCore import Qt


class ResultScreen(QWidget):

    def __init__(self, main_window):
        super().__init__()

        self.main_window = main_window
        self.setStyleSheet(
            "QWidget { background-color: #172033; color: #2f2a22; }"
            "QLabel { color: #2f2a22; }"
            "QPushButton {"
            "background-color: #f2ead7;"
            "color: #2f2a22;"
            "border: 1px solid #9b927e;"
            "border-radius: 4px;"
            "font-size: 17px;"
            "padding: 10px 18px;"
            "}"
            "QPushButton:hover { background-color: #fffaf0; }"
            "QPushButton:pressed { background-color: #ddd2b8; }"
        )

        layout = QVBoxLayout()
        layout.setContentsMargins(50, 30, 50, 30)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setStyleSheet("QScrollArea { background-color: #172033; }")

        paper = QFrame()
        paper.setMaximumWidth(820)
        paper.setStyleSheet(
            "QFrame {"
            "background-color: #f7f0dc;"
            "border: 1px solid #d2c6a8;"
            "border-radius: 2px;"
            "}"
        )
        paper_layout = QVBoxLayout(paper)
        paper_layout.setContentsMargins(52, 42, 52, 38)
        paper_layout.setSpacing(18)

        title = QLabel("事件調査報告書")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(
            "QLabel { font-size: 32px; font-weight: bold; "
            "border-bottom: 2px solid #575044; padding-bottom: 12px; }"
        )

        report_meta = QFrame()
        report_meta.setStyleSheet(
            "QFrame { border: 1px solid #77705f; background-color: #fbf7ea; }"
            "QLabel { background: transparent; }"
        )
        meta_layout = QVBoxLayout(report_meta)
        meta_layout.setContentsMargins(18, 14, 18, 14)
        meta_layout.setSpacing(7)

        self.case_label = QLabel("事件名：消えたUSB")
        self.date_label = QLabel("発生日時：2026年3月12日 21:30")
        self.place_label = QLabel("発生場所：研究室 B")
        self.status_label = QLabel("報告区分：捜査結論")
        for label in (self.case_label, self.date_label, self.place_label, self.status_label):
            label.setStyleSheet("QLabel { font-size: 16px; }")
            meta_layout.addWidget(label)

        verdict_title = QLabel("結　論")
        verdict_title.setStyleSheet(
            "QLabel { font-size: 17px; font-weight: bold; "
            "border-bottom: 1px solid #9e967f; padding-bottom: 5px; }"
        )

        self.verdict = QLabel("犯人は田中である。")
        self.verdict.setWordWrap(True)
        self.verdict.setAlignment(Qt.AlignLeft)
        self.verdict.setStyleSheet(
            "QLabel { font-size: 26px; font-weight: bold; "
            "padding: 8px 10px; border-left: 4px solid #675b43; }"
        )

        reason_title = QLabel("推理の根拠")
        reason_title.setStyleSheet(
            "QLabel { font-size: 17px; font-weight: bold; "
            "border-bottom: 1px solid #9e967f; padding-bottom: 5px; }"
        )

        self.summary = QLabel(
            "USBを持ち出した直後に研究室の外の行動時間とカメラの停止時間が重なっており、"
            "鍵の管理とアリバイの両方にズレがあった。"
        )
        self.summary.setWordWrap(True)
        self.summary.setStyleSheet(
            "QLabel { font-size: 18px; line-height: 150%; "
            "background-color: #fbf7ea; border: 1px solid #d5ccb2; "
            "padding: 14px; }"
        )

        memo_title = QLabel("捜査メモ")
        memo_title.setStyleSheet(
            "QLabel { font-size: 17px; font-weight: bold; "
            "border-bottom: 1px solid #9e967f; padding-bottom: 5px; }"
        )

        self.memo = QLabel("　")
        self.memo.setMinimumHeight(76)
        self.memo.setWordWrap(True)
        self.memo.setStyleSheet(
            "QLabel { font-size: 16px; line-height: 150%; "
            "background: transparent; border: 1px solid #bdb395; "
            "padding: 12px; }"
        )

        sign_layout = QHBoxLayout()
        sign_layout.addStretch()
        investigator = QLabel("担当捜査官：＿＿＿＿＿＿")
        investigator.setStyleSheet("QLabel { font-size: 16px; padding-top: 8px; }")
        sign_layout.addWidget(investigator)

        retry_button = QPushButton("タイトルへ戻る")
        retry_button.clicked.connect(
            lambda: self.main_window.show_screen(
                self.main_window.title_screen
            )
        )
        retry_button.setFixedWidth(180)

        paper_layout.addWidget(title)
        paper_layout.addWidget(report_meta)
        paper_layout.addWidget(verdict_title)
        paper_layout.addWidget(self.verdict)
        paper_layout.addWidget(reason_title)
        paper_layout.addWidget(self.summary)
        paper_layout.addWidget(memo_title)
        paper_layout.addWidget(self.memo)
        paper_layout.addLayout(sign_layout)
        paper_layout.addWidget(retry_button, 0, Qt.AlignHCenter)

        scroll_layout = QVBoxLayout()
        scroll_layout.setAlignment(Qt.AlignHCenter)
        scroll_layout.setContentsMargins(0, 0, 0, 0)
        scroll_layout.addWidget(paper)

        scroll_container = QWidget()
        scroll_container.setLayout(scroll_layout)
        scroll.setWidget(scroll_container)
        layout.addWidget(scroll)

        self.setLayout(layout)

    def set_report(self, suspect, reason):
        is_correct = suspect == "田中"
        self.verdict.setText(
            f"犯人は「{suspect}」である。" if is_correct
            else f"推理の結論として「{suspect}」を選択した。"
        )

        if reason.strip():
            self.memo.setText(reason.strip())
        else:
            self.memo.setText("推理理由は記載されていない。")
