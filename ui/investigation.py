from pathlib import Path
import json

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


class InvestigationScreen(QWidget):

    def __init__(self, main_window):
        super().__init__()

        self.main_window = main_window

        with (Path(__file__).resolve().parent.parent / "cases.json").open(
            "r", encoding="utf-8"
        ) as case_file:
            case = json.load(case_file)[0]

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
        layout.setContentsMargins(40, 20, 40, 20)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setStyleSheet("QScrollArea { background-color: #172033; }")

        paper = QFrame()
        paper.setMaximumWidth(1100)
        paper.setStyleSheet(
            "QFrame { background-color: #f7f0dc; "
            "border: 1px solid #d2c6a8; border-radius: 2px; }"
        )
        paper_layout = QVBoxLayout(paper)
        paper_layout.setContentsMargins(44, 30, 44, 30)
        paper_layout.setSpacing(14)

        title = QLabel("捜査記録")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(
            "QLabel { font-size: 32px; font-weight: bold; "
            "border-bottom: 2px solid #575044; padding-bottom: 10px; }"
        )

        case_heading = QLabel(f"{case['title']}  |  {case['location']}")
        case_heading.setWordWrap(True)
        case_heading.setStyleSheet(
            "QLabel { font-size: 20px; font-weight: bold; "
            "border-bottom: 1px solid #b3aa91; padding-bottom: 7px; }"
        )

        instruction = QLabel(
            "証拠と容疑者の証言を照らし合わせ、食い違いがないか確認しましょう。"
        )
        instruction.setWordWrap(True)
        instruction.setStyleSheet("QLabel { font-size: 17px; }")

        def section_heading(text):
            label = QLabel(text)
            label.setStyleSheet(
                "QLabel { font-size: 19px; font-weight: bold; "
                "border-bottom: 1px solid #9e967f; padding-bottom: 5px; }"
            )
            return label

        paper_layout.addWidget(title)
        paper_layout.addWidget(case_heading)
        paper_layout.addWidget(instruction)
        paper_layout.addWidget(section_heading("確認する証拠"))

        evidence_box = QFrame()
        evidence_box.setStyleSheet(
            "QFrame { background-color: #fbf7ea; border: 1px solid #bbb092; }"
        )
        evidence_layout = QVBoxLayout(evidence_box)
        evidence_layout.setContentsMargins(16, 10, 16, 10)
        evidence_layout.setSpacing(2)

        for index, evidence in enumerate(case["evidence"], 1):
            evidence_row = QLabel(f"{index}.  {evidence}")
            evidence_row.setWordWrap(True)
            evidence_row.setStyleSheet(
                "QLabel { font-size: 16px; padding: 6px 4px; "
                "border-bottom: 1px solid #ddd4bc; }"
            )
            evidence_layout.addWidget(evidence_row)
        paper_layout.addWidget(evidence_box)

        paper_layout.addWidget(section_heading("容疑者"))
        suspect_cards = QFrame()
        suspect_layout = QHBoxLayout(suspect_cards)
        suspect_layout.setContentsMargins(0, 0, 0, 0)
        suspect_layout.setSpacing(12)
        suspect_cards.setStyleSheet(
            "QFrame { background: transparent; border: none; }"
        )

        for suspect in case["suspects"]:
            card = QFrame()
            card.setStyleSheet(
                "QFrame { background-color: #fbf7ea; "
                "border: 1px solid #a79e84; border-radius: 2px; }"
            )
            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(14, 11, 14, 11)
            card_layout.setSpacing(6)

            name = QLabel(suspect["name"])
            name.setAlignment(Qt.AlignCenter)
            name.setStyleSheet(
                "QLabel { font-size: 20px; font-weight: bold; "
                "border-bottom: 1px solid #c9c0a5; padding-bottom: 5px; }"
            )
            card_layout.addWidget(name)

            details = [
                ("職業・関係", f"{suspect['role']} ／ {suspect['relationship']}"),
                ("アリバイ", suspect["alibi"]),
            ]
            for label_text, value_text in details:
                detail = QLabel(f"<b>{label_text}</b><br>{value_text}")
                detail.setWordWrap(True)
                detail.setStyleSheet(
                    "QLabel { font-size: 14px; border: none; padding: 2px 0; }"
                )
                card_layout.addWidget(detail)

            suspect_layout.addWidget(card)

        paper_layout.addWidget(suspect_cards)

        buttons = QHBoxLayout()
        buttons.setSpacing(16)

        back_button = QPushButton("事件概要へ戻る")
        back_button.clicked.connect(
            lambda: self.main_window.show_screen(
                self.main_window.case_detail_screen
            )
        )

        next_button = QPushButton("容疑者に質問する")
        next_button.clicked.connect(
            lambda: self.main_window.show_screen(
                self.main_window.interrogation_screen
            )
        )

        buttons.addWidget(back_button)
        buttons.addStretch()
        buttons.addWidget(next_button)
        paper_layout.addLayout(buttons)

        scroll_contents = QWidget()
        scroll_layout = QVBoxLayout(scroll_contents)
        scroll_layout.setContentsMargins(0, 0, 0, 0)
        scroll_layout.addWidget(paper, 0, Qt.AlignHCenter)
        scroll.setWidget(scroll_contents)
        layout.addWidget(scroll)
        self.setLayout(layout)
