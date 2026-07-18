import pathlib
import pathlib

from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QTableWidgetItem, QHeaderView, QFileDialog, QMessageBox

from src.controller.history import HistoryController, SetStatCommand
from src.data.f0mv.stat_block import F0MVMachineStatBlock, StatBlockFieldMetadata
from src.model.model          import F0MVStatBlockDataModel
from src.view.editor          import StatsEditorView
from src.widgets.widgets import dddButton


class StatEditionController:

    def __init__(self, app, view: StatsEditorView, model: F0MVStatBlockDataModel):
        self.app = app
        self.view:    StatsEditorView        = view
        self.model:   F0MVStatBlockDataModel = model
        self.history: HistoryController      = HistoryController()

        self.preview_fields:     tuple[StatBlockFieldMetadata, ...] = None
        self.preview_field_idxs: tuple[int, ...]                    = None

        self._setup_button_hooks()

    def populate_table_editor(self):
        total_rows = len(self.model.stat_blocks)
        total_cols = 30

        self.view.stats_table_editor.setRowCount(total_rows)
        self.view.stats_table_editor.setColumnCount(total_cols)
        self.view.stats_table_editor.setVerticalHeaderLabels(self.model.settings.MACHINE_NAMES_BY_ID[:total_rows])

        for i, block in enumerate(self.model.stat_blocks):
            for j, field in enumerate(block.fields):
                self.view.stats_table_editor.setItem(i, j, QTableWidgetItem(str(block.get_value(j))))

        header = self.view.stats_table_editor.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Fixed)
        self.view.stats_table_editor.setFont(self.view.custom_style.font_code)
        for i in range(total_rows):
            self.view.stats_table_editor.setRowHeight(i, 20)
        for j in range(total_cols):
            self.view.stats_table_editor.setColumnWidth(j, 36)

            for i in range(total_rows):
                cell = self.view.stats_table_editor.item(i, j)
                if cell is not None: cell.setTextAlignment(Qt.AlignmentFlag.AlignCenter)

    def populate_preview(self, current_row, current_col):

        self.view.stat_block_preview.labels[0].setText(str(self.model.settings.MACHINE_NAMES_BY_ID[current_row]))

        self.view.stat_block_preview.labels[1].setText(
            f"{self.model.stat_blocks[current_row].hysteresisMinimum.value / 4:.2f}".rstrip('0').rstrip('.') + "-" + f"{self.model.stat_blocks[current_row].hysteresisMaximum.value / 4:.2f}".rstrip('0').rstrip('.') + " km/h"
        )
        self.view.stat_block_preview.stat_bars[0].setValue(
            self.model.stat_blocks[current_row].hysteresisMaximum.value
        )
        self.view.stat_block_preview.labels[4].setText(
            f"{self.model.stat_blocks[current_row].boostHysteresisMinimum.value / 4:.2f}".rstrip('0').rstrip('.') + "-" + f"{self.model.stat_blocks[current_row].boostHysteresisMaximum.value / 4:.2f}".rstrip('0').rstrip('.') + " km/h"
        )
        self.view.stat_block_preview.stat_bars[3].setValue(
            self.model.stat_blocks[current_row].boostHysteresisMaximum.value
        )
        for i, field in enumerate(self.preview_fields):
            self.view.stat_block_preview.labels[(2+i) if i<2 else (3+i)].setText(
                (
                    f"{self.model.stat_blocks[current_row].get_value(stat_idx=self.preview_field_idxs[i]) * field.conversion_factor:.2f}".rstrip('0').rstrip('.')
                    if field.unit_name in ["km/h", "kmh/frame", "º/s", "º", "s"]
                    else str(int(self.model.stat_blocks[current_row].get_value(stat_idx=self.preview_field_idxs[i]) * field.conversion_factor))
                 ) + " " + field.unit_name
            )
            self.view.stat_block_preview.stat_bars[(1+i) if i<2 else (2+i)].setValue(
                self.model.stat_blocks[current_row].get_value(stat_idx=self.preview_field_idxs[i])
            )

        acc_values  = self.model.stat_blocks[current_row].accelerationRate
        acc_threshs = self.model.stat_blocks[current_row].accelerationThresholds

        self.view.acceleration_preview.labels[0].setText(f"{acc_values[0].value:.2f}".rstrip('0').rstrip('.')  + " km/h")
        self.view.acceleration_preview.labels[1].setText(f"{acc_values[1].value:.2f}".rstrip('0').rstrip('.')  + " km/h")
        self.view.acceleration_preview.labels[2].setText(f"{acc_values[2].value:.2f}".rstrip('0').rstrip('.')  + " km/h")
        self.view.acceleration_preview.labels[3].setText(f"{acc_values[3].value:.2f}".rstrip('0').rstrip('.')  + " km/h")
        self.view.acceleration_preview.labels[4].setText(f"{acc_threshs[0].value:.2f}".rstrip('0').rstrip('.')  + " kmh/frame")
        self.view.acceleration_preview.labels[5].setText(f"{acc_threshs[1].value:.2f}".rstrip('0').rstrip('.')  + " kmh/frame")
        self.view.acceleration_preview.labels[6].setText(f"{acc_threshs[2].value:.2f}".rstrip('0').rstrip('.')  + " kmh/frame")

        data_points_x = [0]
        data_points_y = [0]
        for i, acc in enumerate(acc_values):
            if i < 3:
                delta_t = ((acc_threshs[i].value / 4) - data_points_y[-1]) / (acc.value * 60 / 4)
                data_points_y.append(acc_threshs[i].value / 4)
            else:
                delta_t = ((self.model.stat_blocks[current_row].hysteresisMaximum.value / 4) - data_points_y[-1]) / (acc.value * 60 / 4)
                data_points_y.append(self.model.stat_blocks[current_row].hysteresisMaximum.value / 4)
            data_points_x.append(data_points_x[-1] + delta_t)

        data_points_x.append(20)
        data_points_y.append(self.model.stat_blocks[current_row].hysteresisMaximum.value / 4)

        self.view.acceleration_graph.plot_item.setData(data_points_x, data_points_y)

    def update_rom(self, path: str):

        self.app.enable_saving()

        data = bytearray(pathlib.Path(path).read_bytes())

        header = data[0xA0:0xB0]
        if header.decode("ascii") != ("F-ZERO ADVAN" "AFZE"):
            msg_box = QMessageBox(parent=self.app.window())
            msg_box.setWindowTitle("Incorrect ROM header!")
            msg_box.setText(f'Unsupported ROM header! Expected codes F-ZERO ADVAN, AFZE, got {header[:12].decode("ascii")}, {header[12:].decode("ascii")}.')
            msg_box.setIcon(QMessageBox.Icon.Warning)

            msg_box.setWindowFlags(msg_box.windowFlags() | Qt.WindowType.CustomizeWindowHint)
            msg_box.setWindowFlag(Qt.WindowType.WindowMaximizeButtonHint, False)

            msg_box.setStyleSheet("QLabel{ min-width: 250px; min-height: 120px; }")

            msg_box.exec()

            return

        # Update ROM data
        self.model.rom_path = path
        self.model.rom_data = data

        # Update statblock data
        self.model.stat_blocks = [
            F0MVMachineStatBlock(self.model.settings.MACHINE_STAT_BLOCK_ADDRESS + i * F0MVMachineStatBlock.sizeof)
            for i in range(self.model.settings.MACHINE_AMOUNT)
        ]
        for block in self.model.stat_blocks:
            block.fill(self.model.rom_data)

        auto_select: bool = False
        # Initialize editor if needed
        if not self.view.fully_started:
            self.preview_fields = (
                self.model.stat_blocks[0].fields[9],   # Speed ret.
                self.model.stat_blocks[0].fields[10],  # Strafing speed
                *self.model.stat_blocks[0].fields[13:],
            )
            self.preview_field_idxs = (9, 10, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29)

            self.view._setup_layout(
                [field.display_name for field in self.model.stat_blocks[0].fields],
                self.preview_fields
            )
            self._setup_hooks()
            self._setup_button_hooks()
            auto_select = True

        # Reset edit history
        self.history = HistoryController()
        self._setup_action_availability()

        # Update editor
        self.populate_table_editor()
        if auto_select: self.view.stats_table_editor.setCurrentCell(0, 0)
        self.populate_preview(self.view.stats_table_editor.currentRow(), self.view.stats_table_editor.currentColumn())

        # Update ROM name
        self.view.update_rom_name(pathlib.Path(self.model.rom_path).name)

    def undo(self):
        self.history.undo(self.model.stat_blocks)
        undone_command = self.history.history[self.history.next_command_idx]
        if isinstance(undone_command, SetStatCommand):
            self.populate_table_editor()
            self.view.stats_table_editor.setCurrentCell(undone_command.machine_id, undone_command.stat_id)
            self.populate_preview(undone_command.machine_id, undone_command.stat_id)
        self._setup_action_availability()

    def redo(self):
        self.history.redo(self.model.stat_blocks)
        redone_command = self.history.history[self.history.next_command_idx-1]
        if isinstance(redone_command, SetStatCommand):
            self.populate_table_editor()
            self.view.stats_table_editor.setCurrentCell(redone_command.machine_id, redone_command.stat_id)
            self.populate_preview(redone_command.machine_id, redone_command.stat_id)
        self._setup_action_availability()

    # ===================================
    # HOOKS
    # ===================================

    def _setup_hooks(self):
        self.view.stats_table_editor.currentCellChanged.connect(self._on_table_editor_focus_changed)
        self.view.stats_table_editor.itemDelegate().commitData.connect(self._on_value_inputted)

    def _setup_button_hooks(self):
        self.view.buttons['load'].clicked.connect(self._show_file_dialog)
        self.view.buttons['save'].clicked.connect(self._write_to_file)
        self.view.buttons['undo'].clicked.connect(self.undo)
        self.view.buttons['redo'].clicked.connect(self.redo)

    def _on_value_inputted(self, _):
        self._on_table_editor_focus_changed(
            self.view.stats_table_editor.currentRow(),
            self.view.stats_table_editor.currentColumn(),
            self.view.stats_table_editor.currentRow(),
            self.view.stats_table_editor.currentColumn(),
        )

    def _on_table_editor_focus_changed(self, row, col, prev_row, prev_col):
        def is_cell_text_valid(cell_text: str):
            return (
                cell_text.isdigit()
                and self.model.stat_blocks[prev_row].is_value_valid(int(cell_text), stat_idx=prev_col)
            )

        prev_cell =  self.view.stats_table_editor.item(prev_row, prev_col)
        if prev_cell is not None:
            text = prev_cell.text()

            if is_cell_text_valid(text):
                value     = int(text)
                old_value = self.model.stat_blocks[prev_row].get_value(stat_idx=prev_col)

                if value != old_value:
                    command = SetStatCommand(
                        machine_id = prev_row,
                        stat_id    = prev_col,
                        old_value  = self.model.stat_blocks[prev_row].get_value(stat_idx=prev_col),
                        new_value  = value
                    )
                    command.apply(self.model.stat_blocks)
                    self.history.add_command(command)

                # self.model.stat_blocks[prev_row].set_value(value, stat_idx=prev_col)
                self.populate_preview(row, col)

                self._setup_action_availability()

            else:
                (self.view.stats_table_editor
                    .item(prev_row, prev_col)
                    .setText(str(self.model.stat_blocks[prev_row].get_value(stat_idx=prev_col)))
                )

            if row != prev_row:
                self.populate_preview(row, col)

        else:
            self.populate_preview(row, col)

    def _setup_action_availability(self):
        self.app.set_enable_undo(self.history.can_undo())
        self.app.set_enable_redo(self.history.can_redo())
        self.view.buttons['undo'].setEnabled(self.history.can_undo())
        self.view.buttons['redo'].setEnabled(self.history.can_redo())
        self.view.buttons['load'].setEnabled(True)
        self.view.buttons['save'].setEnabled(len(self.history.history) > 0)


    def _show_file_dialog(self):
        def show_error_dialog(title: str, msg: str):
            msg_box = QMessageBox(parent=self.app.window())
            msg_box.setWindowTitle(title)
            msg_box.setText(msg)
            msg_box.setIcon(QMessageBox.Icon.Warning)

            msg_box.setWindowFlags(msg_box.windowFlags() | Qt.WindowType.CustomizeWindowHint)
            msg_box.setWindowFlag(Qt.WindowType.WindowMaximizeButtonHint, False)

            msg_box.setStyleSheet("QLabel{ min-width: 250px; min-height: 120px; }")

            msg_box.exec()

        file_path, selected_filter = QFileDialog.getOpenFileName(
            caption = "Select a GBA ROM",
            dir     = "/",
            filter  = "GBA ROM Files (*.gba)",
            parent  = self.app
        )

        if not file_path:
            return

        elif not pathlib.Path(file_path).is_file():
            show_error_dialog(
                "ROM not found!",
                f"ROM not found at {file_path}!"
            )
            return

        else:
            self.update_rom(file_path)

        return None

    def _write_to_file(self):
        for block in self.model.stat_blocks:
            self.model.rom_data[block.address : block.address + block.sizeof] = block.serialize()

        pathlib.Path(self.model.rom_path).write_bytes(self.model.rom_data)