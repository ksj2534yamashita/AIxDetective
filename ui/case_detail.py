from pathlib import Path
import json

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLabel,
    QPushButton,
    QFrame,
    QScrollArea,
)
from PySide6.QtCore import Qt


class CaseDetailScreen(QWidget):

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
        layout.setContentsMargins(50, 24, 50, 24)
        layout.setSpacing(16)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setStyleSheet("QScrollArea { background-color: #172033; }")

        paper = QFrame()
        paper.setStyleSheet(
            "QFrame {"
            "background-color: #f7f0dc;"
            "border: 1px solid #d2c6a8;"
            "border-radius: 2px;"
            "}"
        )
        paper_layout = QVBoxLayout(paper)
        paper_layout.setContentsMargins(52, 36, 52, 34)
        paper_layout.setSpacing(16)

        title = QLabel("事件概要報告書")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(
            "QLabel { font-size: 32px; font-weight: bold; "
            "border-bottom: 2px solid #575044; padding-bottom: 12px; }"
        )

        case_name = QLabel("CASE 001：消えたUSB")
        case_name.setStyleSheet(
            "QLabel { font-size: 25px; font-weight: bold; "
            "border-bottom: 1px solid #b3aa91; padding-bottom: 8px; }"
        )

        def section_title(text):
            label = QLabel(text)
            label.setStyleSheet(
                "QLabel { font-size: 18px; font-weight: bold; "
                "border-bottom: 1px solid #9e967f; padding-bottom: 5px; }"
            )
            return label

        def body_box(text):
            label = QLabel(text)
            label.setWordWrap(True)
            label.setStyleSheet(
                "QLabel { font-size: 17px; line-height: 150%; "
                "background-color: #fbf7ea; border: 1px solid #d5ccb2; "
                "padding: 12px 14px; }"
            )
            return label

        def fact_card(label_text, value_text):
            card = QFrame()
            card.setStyleSheet(
                "QFrame { background-color: #fbf7ea; "
                "border: 1px solid #bbb092; }"
            )
            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(12, 9, 12, 9)
            card_layout.setSpacing(4)

            label = QLabel(label_text)
            label.setStyleSheet(
                "QLabel { font-size: 14px; font-weight: bold; "
                "color: #786d55; border: none; }"
            )
            value = QLabel(value_text)
            value.setWordWrap(True)
            value.setStyleSheet(
                "QLabel { font-size: 16px; font-weight: bold; "
                "border: none; }"
            )
            card_layout.addWidget(label)
            card_layout.addWidget(value)
            return card

        paper_layout.addWidget(title)
        paper_layout.addWidget(case_name)

        paper_layout.addWidget(section_title("事件の概要"))
        paper_layout.addWidget(body_box(case["summary"]))

        paper_layout.addWidget(section_title("基本情報"))
        facts = QGridLayout()
        facts.setContentsMargins(0, 0, 0, 0)
        facts.setSpacing(8)

        date_text = case["occurrence_time"].replace("-", "年", 1).replace("-", "月", 1)
        date_text = date_text.replace(" ", "日 ", 1)
        fact_values = [
            ("発生日時", date_text),
            ("発生場所", case["location"]),
            ("紛失品", case["victim"]),
            ("捜査の目的", case["goal"]),
        ]
        for index, (label_text, value_text) in enumerate(fact_values):
            facts.addWidget(fact_card(label_text, value_text), index // 2, index % 2)
        paper_layout.addLayout(facts)

        paper_layout.addWidget(section_title("確認できる証拠"))
        evidence_box = QFrame()
        evidence_box.setStyleSheet(
            "QFrame { background-color: #fbf7ea; border: 1px solid #bbb092; }"
        )
        evidence_layout = QVBoxLayout(evidence_box)
        evidence_layout.setContentsMargins(14, 10, 14, 10)
        evidence_layout.setSpacing(4)

        for index, evidence in enumerate(case["evidence"], 1):
            evidence_label = QLabel(f"{index}.  {evidence}")
            evidence_label.setWordWrap(True)
            evidence_label.setStyleSheet(
                "QLabel { font-size: 16px; padding: 5px 8px; "
                "border-bottom: 1px solid #ddd4bc; }"
            )
            evidence_layout.addWidget(evidence_label)
        paper_layout.addWidget(evidence_box)

        paper_layout.addWidget(section_title("関係者・容疑者"))
        suspects = QFrame()
        suspects_layout = QHBoxLayout(suspects)
        suspects_layout.setContentsMargins(0, 0, 0, 0)
        suspects_layout.setSpacing(12)
        suspects.setStyleSheet("QFrame { background: transparent; border: none; }")

        for suspect in case["suspects"]:
            person = QFrame()
            person_layout = QVBoxLayout(person)
            person_layout.setContentsMargins(14, 12, 14, 12)
            person_layout.setSpacing(7)
            person.setStyleSheet(
                "QFrame { background-color: #fbf7ea; "
                "border: 1px solid #a79e84; border-radius: 2px; }"
            )

            person_name = QLabel(suspect["name"])
            person_name.setAlignment(Qt.AlignCenter)
            person_name.setStyleSheet(
                "QLabel { font-size: 21px; font-weight: bold; "
                "border-bottom: 1px solid #c9c0a5; padding-bottom: 6px; }"
            )
            person_layout.addWidget(person_name)

            for label_text, value_text in [
                ("職業", suspect["role"]),
                ("性格", suspect["personality"]),
                ("関係", suspect["relationship"]),
                ("アリバイ", suspect["alibi"]),
            ]:
                item = QLabel(f"<b>{label_text}</b><br>{value_text}")
                item.setWordWrap(True)
                item.setStyleSheet(
                    "QLabel { font-size: 14px; line-height: 140%; "
                    "border: none; padding: 2px 0; }"
                )
                person_layout.addWidget(item)

            suspects_layout.addWidget(person)

        paper_layout.addWidget(suspects)

        buttons = QHBoxLayout()
        buttons.setSpacing(20)

        back_button = QPushButton("戻る")
        back_button.clicked.connect(
            lambda: self.main_window.show_screen(
                self.main_window.case_select_screen
            )
        )

        start_button = QPushButton("調査開始")
        start_button.clicked.connect(
            lambda: self.main_window.show_screen(
                self.main_window.investigation_screen
            )
        )

        buttons.addWidget(back_button)
        buttons.addWidget(start_button)
        paper_layout.addLayout(buttons)

        scroll_layout = QVBoxLayout()
        scroll_layout.setContentsMargins(0, 0, 0, 0)
        scroll_layout.addWidget(paper)

        scroll_container = QWidget()
        scroll_container.setLayout(scroll_layout)
        scroll.setWidget(scroll_container)
        layout.addWidget(scroll)

        self.setLayout(layout)
