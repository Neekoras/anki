# Copyright: Anki Software, LLC and contributors
# License: GNU AGPL, version 3 or later; http://www.gnu.org/licenses/agpl.html

from aqt.main import AnkiQt
from aqt.qt import QDialog, QLabel, sip


class ClosableDialog(QDialog):
    silentlyClose = True


def test_shutdown_continues_when_closing_a_dialog_deletes_another_widget(
    qapp, mw
) -> None:
    console = ClosableDialog()
    tooltip = QLabel()
    remaining_dialog = ClosableDialog()
    # Closing the console can process events that destroy the tooltip.
    console.rejected.connect(lambda: sip.delete(tooltip))
    widgets = [console, tooltip, remaining_dialog]
    for widget in widgets:
        widget.show()
    mw.app.topLevelWidgets.return_value = widgets

    AnkiQt._checkForUnclosedWidgets(mw)

    assert sip.isdeleted(tooltip)
    assert not console.isVisible()
    assert not remaining_dialog.isVisible()
