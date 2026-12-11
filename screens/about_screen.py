# screens/about_screen.py
import os
import sys
import json
from utils import show_message, show_confirm
from modules.updater import UpdateChecker
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QScrollArea,
                               QPushButton, QTextBrowser, QFrame, QStackedWidget)
from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices
from version import APP_NAME, __version__, AUTHOR, YEAR, DEVELOPER, ORGANIZATION, DEPARTMENT

REPO_URL = "https://github.com/Londimain/Zakazuha"


class AboutScreen(QWidget):
    def __init__(self, main_app):
        super().__init__()
        self.main_app = main_app

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # ================= HEADER (Всегда виден) =================
        header_widget = QWidget()
        header_layout = QVBoxLayout(header_widget)
        header_layout.setContentsMargins(20, 20, 20, 10)
        header_layout.setSpacing(10)

        # Заголовок
        title = QLabel(f'<span style="color: #0078D7; font-size: 34px; font-weight: bold;">{APP_NAME}</span>')
        title.setAlignment(Qt.AlignCenter)
        title.setTextFormat(Qt.RichText)

        subtitle = QLabel(f"Версия {__version__}")
        subtitle.setStyleSheet("font-size: 15px; color: gray; margin-bottom: 5px;")
        subtitle.setAlignment(Qt.AlignCenter)

        # Кнопки управления
        btn_control_layout = QHBoxLayout()
        btn_control_layout.addStretch()

        self.btn_force_update = QPushButton("Проверить обновления")
        self.btn_force_update.setStyleSheet("""
            QPushButton { background-color: #0078D7; color: white; font-weight: bold; padding: 8px 18px; border-radius: 6px; font-size: 13px; border: 1px solid #005a9e; }
            QPushButton:hover { background-color: #005a9e; }
            QPushButton:pressed { background-color: #004578; }
        """)
        self.btn_force_update.setCursor(Qt.PointingHandCursor)
        self.btn_force_update.clicked.connect(self.force_check_update)

        self.btn_toggle_view = QPushButton("История обновлений")
        self.btn_toggle_view.setStyleSheet("""
            QPushButton { background-color: #0078D7; color: white; font-weight: bold; padding: 8px 18px; border-radius: 6px; font-size: 13px; border: 1px solid #005a9e; }
            QPushButton:hover { background-color: #005a9e; }
            QPushButton:pressed { background-color: #004578; }
        """)
        self.btn_toggle_view.setCursor(Qt.PointingHandCursor)
        self.btn_toggle_view.clicked.connect(self.toggle_view)

        btn_control_layout.addWidget(self.btn_force_update)
        btn_control_layout.addWidget(self.btn_toggle_view)
        btn_control_layout.addStretch()

        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)
        header_layout.addLayout(btn_control_layout)
        
        layout.addWidget(header_widget)

        # ================= CONTENT (Переключаемый) =================
        self.stacked_widget = QStackedWidget()
        
        # --- СТРАНИЦА 1: О программе ---
        self.page_about = QScrollArea()
        self.page_about.setWidgetResizable(True)
        self.page_about.setFrameShape(QScrollArea.NoFrame)
        
        about_content = QWidget()
        about_layout = QVBoxLayout(about_content)
        about_layout.setSpacing(15)
        about_layout.setContentsMargins(20, 10, 20, 30)

        # Описание
        desc = QLabel(
            "Настольное приложение для автоматизации работы с прайс-листами поставщиков "
            "и формирования заявок на закупку. Программа позволяет быстро искать товары по "
            "нескольким базам, собирать заявку с защитой от дубликатов, выгружать её в Excel "
            "и вести общую базу отчётов. Рассчитана на работу в небольшой команде с "
            "возможностью использования как локальной, так и общей сетевой базы данных."
        )
        desc.setWordWrap(True)
        desc.setAlignment(Qt.AlignJustify)
        desc.setStyleSheet("font-size: 14px; line-height: 150%;")

        # Возможности
        features_title = QLabel('<span style="color: #0078D7; font-size: 18px;"><b>Основные возможности</b></span>')
        features_title.setTextFormat(Qt.RichText)

        features_items = [
            ("Умный поиск", "Молниеносный поиск по названию и артикулу сразу по всем загруженным базам. Пакетная вставка списка артикулов из Excel."),
            ("Защита от дубликатов", "При добавлении товара, который уже есть в заявке, программа увеличивает количество, а не создаёт новую строку."),
            ("Свои прайс-листы", "Добавление источников по URL или из локального файла с автоматическим распознаванием колонок."),
            ("Колонка «Прайс-лист»", "В заявке видно, из какой базы взят товар. Для ручных товаров отображается «= Своё =»."),
            ("Умное копирование", "Клик по артикулу или наименованию копирует текст в буфер и показывает уведомление «Скопировано»."),
            ("Гибкая работа с заявкой", "Изменение количества, перетаскивание строк мышкой, справочник назначений с защитой паролем."),
            ("Справочник назначений", "Древовидная структура с подкатегориями. Изменения мгновенно применяются ко всем товарам и отчётам."),
            ("Настройка выгрузки в Excel", "Выбор отображаемых колонок (включая «Назначение») и полей шапки документа перед экспортом."),
            ("Умные отчёты", "Хранение полной информации, мгновенный поиск по всем полям, фильтр по датам."),
            ("Защита от конфликтов", "Если отчёт изменён другим пользователем, программа предупредит перед перезаписью."),
            ("Современный интерфейс", "Три встроенные темы и полностью настраиваемая «Своя тема»."),
            ("Сетевая работа", "Пароль администратора и настройки хранятся в самой базе — едины для всей команды."),
            ("Безопасность", "Пароли хранятся в виде хешей PBKDF2-SHA256 с солью. Запрещён запуск двух копий."),
        ]

        features_html = "<ul style='line-height: 170%; margin-left: 10px;'>"
        for name, text in features_items:
            features_html += f"<li style='margin-bottom: 6px;'><b>{name}.</b> {text}</li>"
        features_html += "</ul>"

        features_text = QLabel(features_html)
        features_text.setWordWrap(True)
        features_text.setTextFormat(Qt.RichText)

        # Футер
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        line.setStyleSheet("color: #ccc;")

        btn_repo = QPushButton("Перейти в репозиторий (GitHub)")
        btn_repo.setStyleSheet("""
            QPushButton { background-color: #24292e; color: white; font-weight: bold; padding: 10px 22px; border-radius: 6px; font-size: 13px; }
            QPushButton:hover { background-color: #1b1f23; }
            QPushButton:pressed { background-color: #0d1117; }
        """)
        btn_repo.setCursor(Qt.PointingHandCursor)
        btn_repo.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(REPO_URL)))

        footer = QLabel(
            f"<b>Разработчик:</b> {DEVELOPER}<br>"
            f"<b>Организация:</b> {ORGANIZATION}<br>"
            f"<b>Подразделение:</b> {DEPARTMENT}<br><br>"
            f"© {YEAR} — Все права защищены."
        )
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("color: gray; font-size: 12px; margin-top: 10px;")

        about_layout.addWidget(desc)
        about_layout.addWidget(features_title)
        about_layout.addWidget(features_text)
        about_layout.addWidget(line)
        about_layout.addStretch()
        about_layout.addWidget(btn_repo, 0, Qt.AlignHCenter)
        about_layout.addWidget(footer)
        
        self.page_about.setWidget(about_content)

        # --- СТРАНИЦА 2: История обновлений ---
        self.page_changelog = QWidget()
        changelog_layout = QVBoxLayout(self.page_changelog)
        changelog_layout.setContentsMargins(20, 10, 20, 20)

        self.changelog_browser = QTextBrowser()
        # Черный фон для истории обновлений
        self.changelog_browser.setStyleSheet("""
            QTextBrowser {
                background-color: #1e1e1e;
                color: #e0e0e0;
                font-size: 14px;
                border: 1px solid #333;
                padding: 15px;
                border-radius: 4px;
            }
        """)
        changelog_layout.addWidget(self.changelog_browser)

        # Добавляем обе страницы в стек
        self.stacked_widget.addWidget(self.page_about)
        self.stacked_widget.addWidget(self.page_changelog)
        
        layout.addWidget(self.stacked_widget)

    def toggle_view(self):
        current_index = self.stacked_widget.currentIndex()
        if current_index == 0:
            # Переключаем на историю
            self.load_changelog_data()
            self.stacked_widget.setCurrentIndex(1)
            self.btn_toggle_view.setText("О программе")
        else:
            # Переключаем обратно на описание
            self.stacked_widget.setCurrentIndex(0)
            self.btn_toggle_view.setText("История обновлений")

    def load_changelog_data(self):
        # 1. Сетевая папка рядом с базой
        update_dir = os.path.dirname(self.main_app.db_path)
        json_path = os.path.join(update_dir, "version.json")

        # 2. Локально рядом с exe / скриптом
        if not os.path.exists(json_path):
            if getattr(sys, 'frozen', False):
                base_dir = os.path.dirname(sys.executable)
            else:
                base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            json_path = os.path.join(base_dir, "version.json")

        # 3. Внутри ресурсов EXE
        if not os.path.exists(json_path):
            asset_dir = getattr(sys, '_MEIPASS', None)
            if asset_dir:
                json_path = os.path.join(asset_dir, "version.json")

        html = "<h2 style='color: #4da6ff; text-align: center;'>История обновлений</h2>"

        if os.path.exists(json_path):
            try:
                with open(json_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)

                history = data.get("history", [])
                if not history and "latest_version" in data:
                    history.append({
                        "version": data["latest_version"],
                        "date": "Последнее обновление",
                        "notes": data.get("release_notes", "")
                    })

                for item in history:
                    ver = item.get("version", "0.0.0")
                    date = item.get("date", "Без даты")
                    notes = item.get("notes", "Информация отсутствует.")
                    notes_html = notes.replace("\n", "<br>")

                    html += (
                        f"<h3 style='color: #4da6ff; margin-bottom: 5px;'>"
                        f"Версия {ver} "
                        f"<span style='color: #888; font-size: 12px; font-weight: normal;'>({date})</span>"
                        f"</h3>"
                    )
                    html += f"<p style='line-height: 150%; margin-top: 0; color: #e0e0e0;'>{notes_html}</p>"
                    html += "<hr style='border: 1px solid #444; margin-bottom: 15px;'>"

            except Exception as e:
                html += f"<p style='color: #ff6b6b;'>Ошибка чтения файла обновлений: {e}</p>"
        else:
            html += "<p style='text-align: center; color: #e0e0e0;'>Файл <b>version.json</b> не найден.</p>"
            html += f"<p style='text-align: center; color: #888;'>Проверенный путь:<br>{json_path}</p>"

        self.changelog_browser.setHtml(html)

    def force_check_update(self):
        self.btn_force_update.setText("Проверка...")
        self.btn_force_update.setEnabled(False)

        update_dir = os.path.dirname(self.main_app.db_path)
        self.update_checker = UpdateChecker(__version__, update_dir)

        self.update_checker.no_updates.connect(self.on_no_updates)
        self.update_checker.error_occurred.connect(self.on_update_error)
        self.update_checker.update_found.connect(self.on_update_found)

        self.update_checker.start()

    def reset_update_button(self):
        self.btn_force_update.setText("Проверить обновления")
        self.btn_force_update.setEnabled(True)

    def on_no_updates(self):
        self.reset_update_button()
        show_message(self, "Обновления", "У вас установлена последняя версия программы.")

    def on_update_error(self, err):
        self.reset_update_button()
        show_message(self, "Ошибка", err, is_error=True)

    def on_update_found(self, update_data):
        self.reset_update_button()
        latest = update_data.get("latest_version")
        notes = update_data.get("release_notes", "")
        url = update_data.get("download_url", "")

        msg = f"Доступна новая версия: {latest}\n\nЧто нового:\n{notes}\n\nОбновить сейчас?"
        if show_confirm(self, "Доступно обновление", msg):
            self.main_app.perform_update(url)