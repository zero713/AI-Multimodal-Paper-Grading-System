"""项目配置。"""
from dataclasses import dataclass


@dataclass
class Settings:
    review_confidence_threshold: float = 0.75

