import os
import ctypes
import ui
from scriptHandler import script
import globalPluginHandler

ADDON_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOICES = {
    "simplex": ("Simplex voice evacuation", os.path.join(ADDON_DIR, "samples", "simplex.mp3")),
    "notifier": ("Notifier voice evacuation", os.path.join(ADDON_DIR, "samples", "notifier.mp3")),
    "honeywell": ("Honeywell voice evacuation", os.path.join(ADDON_DIR, "samples", "honeywell.mp3")),
    "siemens": ("Siemens voice evacuation", os.path.join(ADDON_DIR, "samples", "siemens.mp3")),
}
_alias = "fireAlarmTTS"

def _play(key):
    name, path = VOICES[key]
    if not os.path.isfile(path):
        ui.message(f"{name} sample not included yet. Send a TalkBack video.")
        return
    winmm = ctypes.windll.winmm
    winmm.mciSendStringW(f'close {_alias}', None, 0, None)
    winmm.mciSendStringW(f'open "{path}" type mpegvideo alias {_alias}', None, 0, None)
    winmm.mciSendStringW(f'play {_alias}', None, 0, None)
    ui.message(f"Playing {name}")

class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    @script(description="Play Simplex sample", gesture="kb:NVDA+alt+s")
    def script_simplex(self, gesture): _play("simplex")
    @script(description="Play Notifier sample", gesture="kb:NVDA+alt+n")
    def script_notifier(self, gesture): _play("notifier")
    @script(description="Play Honeywell sample", gesture="kb:NVDA+alt+h")
    def script_honeywell(self, gesture): _play("honeywell")
    @script(description="Play Siemens sample", gesture="kb:NVDA+alt+e")
    def script_siemens(self, gesture): _play("siemens")
    @script(description="Stop sample", gesture="kb:NVDA+alt+0")
    def script_stop(self, gesture):
        ctypes.windll.winmm.mciSendStringW(f'close {_alias}', None, 0, None)
        ui.message("Stopped")
