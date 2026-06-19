"""DuPont analysis: decompose Return on Equity (ROE) into its 3-factor and
5-factor drivers, so you can see *why* a company's ROE is what it is."""

from .model import ThreeFactor, FiveFactor, three_factor, five_factor

__all__ = ["ThreeFactor", "FiveFactor", "three_factor", "five_factor"]
