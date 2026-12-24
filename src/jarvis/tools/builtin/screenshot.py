"""Screenshot tool implementation for OCR capture."""

from typing import Dict, Any, Optional
import os
import tempfile
import subprocess
import shutil
from ...debug import debug_log
from ..base import Tool, ToolContext
from ..types import ToolExecutionResult

class ScreenshotTool(Tool):
    """Tool for capturing screenshots and performing OCR."""

    @property
    def name(self) -> str:
        return "screenshot"

    @property
    def description(self) -> str:
        return "Capture a selected screen region and OCR the text. Use only if the OCR will materially help."

    @property
    def inputSchema(self) -> Dict[str, Any]:
        return {
            "type": "object",
            "properties": {},
            "required": []
        }

    def run(self, args: Optional[Dict[str, Any]], context: ToolContext) -> ToolExecutionResult:
        """Execute the screenshot tool."""
        context.user_print("📸 Capturing a screenshot for OCR…")
        debug_log("screenshot: capturing OCR...", "screenshot")
        # Inline OCR capture logic (previously in separate helper)
        ocr_text: str = ""
        sc = shutil.which("screencapture")
        if sc:
            tmpdir = tempfile.mkdtemp(prefix="jarvis_ocr_")
            png_path = os.path.join(tmpdir, "shot.png")
            try:
                cmd = [sc, "-i", png_path]
                try:
                    ret = subprocess.run(cmd)
                except Exception:
                    ret = None  # type: ignore
                if ret and getattr(ret, "returncode", 1) == 0 and os.path.exists(png_path):
                    tess = shutil.which("tesseract")
                    if tess:
                        try:
                            import pytesseract  # type: ignore
                            from PIL import Image  # type: ignore
                            with Image.open(png_path) as im:
                                text = pytesseract.image_to_string(im)
                                if text and text.strip():
                                    ocr_text = text.strip()
                        except Exception:
                            pass
            finally:
                try:
                    if os.path.exists(png_path):
                        os.remove(png_path)
                    os.rmdir(tmpdir)
                except Exception:
                    pass
        debug_log(f"screenshot: ocr_chars={len(ocr_text)}", "screenshot")
        if not ocr_text:
            return ToolExecutionResult(False, "", "Aucun texte reconnu. Vérifiez la capture et Tesseract.")
        context.user_print("✅ Screenshot processed.")
        # Return raw OCR text as tool result (no LLM processing here)
        return ToolExecutionResult(success=True, reply_text=ocr_text)


def _active_text():
    import ctypes
    from ctypes import wintypes
    from PIL import ImageGrab
    import pytesseract

    user = ctypes.windll.user32
    user.GetForegroundWindow.restype = wintypes.HWND
    hwnd = user.GetForegroundWindow()
    rect = wintypes.RECT()
    if not hwnd or not user.GetWindowRect(wintypes.HWND(hwnd), ctypes.byref(rect)):
        raise OSError("Fenêtre indisponible")
    width, height = rect.right - rect.left, rect.bottom - rect.top
    if not (0 < width <= 8192 and 0 < height <= 4320 and width * height <= 17000000):
        raise ValueError("Dimensions invalides")
    box = rect.left, rect.top, rect.right, rect.bottom
    with ImageGrab.grab(bbox=box, all_screens=True) as image:
        if user.GetForegroundWindow() != hwnd:
            raise OSError("Fenêtre modifiée")
        return pytesseract.image_to_string(image, lang="fra+eng", timeout=8).strip()


def explain_window():
    """Never pass screen data to chat, task history or a remote provider."""
    try:
        text = _active_text().casefold()
    except Exception:
        return "Lecture locale indisponible. Vérifiez la fenêtre et Tesseract en français et anglais."
    if not text:
        return "Aucun texte lisible dans la fenêtre active."
    for markers, advice in (
        (("access denied", "accès refusé", "permission denied"),
         "Un accès semble refusé. Vérifiez les droits de votre compte sur la ressource."),
        (("file not found", "fichier introuvable", "no such file"),
         "Un fichier semble introuvable. Vérifiez son nom et son emplacement."),
        (("connection refused", "connexion refusée"),
         "La connexion semble refusée. Vérifiez que le service visé est démarré."),
        (("out of memory", "mémoire insuffisante"),
         "La mémoire semble insuffisante. Vérifiez son utilisation dans le gestionnaire des tâches."),
    ):
        if any(marker in text for marker in markers):
            return advice
    return "J’ai lu du texte, mais je ne reconnais pas d’erreur précise. Quel message souhaitez-vous examiner ?"
