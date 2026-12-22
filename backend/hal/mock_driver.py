# backend/hal/mock_driver.py
from backend.hal.base import GPUDriver, GPUInfo


class MockGPUDriver(GPUDriver):
    """Simulated GPUs for laptop development. No real hardware needed."""

    def __init__(self, num_gpus: int = 2):
        self._gpus: dict[int, GPUInfo] = {
            i: GPUInfo(
                index=i,
                name="NVIDIA H100 80GB (mock)",
                total_memory_mb=81920,
                utilization_pct=0.0,
                memory_used_mb=0,
            )
            for i in range(num_gpus)
        }
        # Which job holds each GPU, e.g. {0: "job-42"}
        self._owners: dict[int, str] = {}

    def list_gpus(self) -> list[GPUInfo]:
        return [self._refresh(gpu) for gpu in self._gpus.values()]

    def get_gpu(self, index: int) -> GPUInfo:
        if index not in self._gpus:
            raise KeyError(f"No GPU with index {index}")
        return self._refresh(self._gpus[index])

    def allocate(self, index: int, job_id: str) -> None:
        if index not in self._gpus:
            raise KeyError(f"No GPU with index {index}")
        if index in self._owners:
            raise RuntimeError(
                f"GPU {index} is already held by {self._owners[index]}"
            )
        self._owners[index] = job_id

    def release(self, index: int, job_id: str) -> None:
        if self._owners.get(index) != job_id:
            raise RuntimeError(f"Job {job_id} does not hold GPU {index}")
        del self._owners[index]

    def _refresh(self, gpu: GPUInfo) -> GPUInfo:
        """Return a copy of the GPU with allocation status filled in."""
        return GPUInfo(
            index=gpu.index,
            name=gpu.name,
            total_memory_mb=gpu.total_memory_mb,
            utilization_pct=gpu.utilization_pct,
            memory_used_mb=gpu.memory_used_mb,
            is_allocated=gpu.index in self._owners,
        )