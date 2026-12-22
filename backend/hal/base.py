# backend/hal/base.py
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class GPUInfo:
    index: int
    name: str
    total_memory_mb: int
    utilization_pct: float
    memory_used_mb: int
    is_allocated: bool = False


class GPUDriver(ABC):
    """Common interface for all GPU backends (mock, CPU, NVIDIA)."""

    @abstractmethod
    def list_gpus(self) -> list[GPUInfo]:
        """Return every GPU this driver can see."""

    @abstractmethod
    def get_gpu(self, index: int) -> GPUInfo:
        """Return one GPU by index. Raise KeyError if it doesn't exist."""

    @abstractmethod
    def allocate(self, index: int, job_id: str) -> None:
        """Mark a GPU as held by a job. Raise RuntimeError if already allocated."""

    @abstractmethod
    def release(self, index: int, job_id: str) -> None:
        """Free a GPU held by the given job."""