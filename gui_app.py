"""Desktop GUI launcher for Fund Layering Detector."""

from finforensic_core.gui import launch
from finforensic_layering_detector.layering import analyze

if __name__ == "__main__":
    launch("Fund Layering Detector", analyze, db_path="finforensic-layering-detector-cases.db")
