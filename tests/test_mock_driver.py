# tests/test_mock_driver.py
import pytest

from backend.hal.mock_driver import MockGPUDriver


def test_lists_two_free_gpus_by_default():
    driver = MockGPUDriver()
    gpus = driver.list_gpus()
    assert len(gpus) == 2
    assert all(not g.is_allocated for g in gpus)


def test_allocate_marks_gpu_as_busy():
    driver = MockGPUDriver()
    driver.allocate(0, "job-1")
    assert driver.get_gpu(0).is_allocated is True
    assert driver.get_gpu(1).is_allocated is False


def test_double_allocation_is_blocked():
    driver = MockGPUDriver()
    driver.allocate(0, "job-1")
    with pytest.raises(RuntimeError):
        driver.allocate(0, "job-2")


def test_only_owner_can_release():
    driver = MockGPUDriver()
    driver.allocate(0, "job-1")
    with pytest.raises(RuntimeError):
        driver.release(0, "job-2")
    assert driver.get_gpu(0).is_allocated is True


def test_release_frees_gpu():
    driver = MockGPUDriver()
    driver.allocate(0, "job-1")
    driver.release(0, "job-1")
    assert driver.get_gpu(0).is_allocated is False


def test_unknown_gpu_index_raises():
    driver = MockGPUDriver()
    with pytest.raises(KeyError):
        driver.get_gpu(5)
    with pytest.raises(KeyError):
        driver.allocate(5, "job-1")